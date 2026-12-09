locals {
  runtime_role_arns = [for name in [
    "backend-execution", "frontend-execution", "database-job-execution",
    "backend-task", "frontend-task", "database-job-task",
  ] : "arn:${data.aws_partition.current.partition}:iam::${data.aws_caller_identity.current.account_id}:role/${local.name_prefix}-${name}"]
}

data "aws_iam_policy_document" "runtime_boundary" {
  statement {
    sid       = "EcrAuthentication"
    actions   = ["ecr:GetAuthorizationToken"]
    resources = ["*"]
  }
  statement {
    sid       = "PullOnlyPilotImages"
    actions   = ["ecr:BatchCheckLayerAvailability", "ecr:BatchGetImage", "ecr:GetDownloadUrlForLayer"]
    resources = [for repository in aws_ecr_repository.application : repository.arn]
  }
  statement {
    sid       = "WriteOnlyPilotLogs"
    actions   = ["logs:CreateLogStream", "logs:PutLogEvents"]
    resources = ["arn:${data.aws_partition.current.partition}:logs:${var.aws_region}:${data.aws_caller_identity.current.account_id}:log-group:/imperator/${var.environment}/*:*"]
  }
  statement {
    sid     = "ReadOnlyPilotDatabaseCredentials"
    actions = ["secretsmanager:GetSecretValue"]
    resources = [
      var.application_database_secret_arn,
      # The RDS-managed owner secret ARN is allocated only after CreateDBInstance.
      "arn:${data.aws_partition.current.partition}:secretsmanager:${var.aws_region}:${data.aws_caller_identity.current.account_id}:secret:rds!db-*",
    ]
  }
  statement {
    sid       = "DecryptOnlyThroughRegionalSecretsManager"
    actions   = ["kms:Decrypt"]
    resources = ["arn:${data.aws_partition.current.partition}:kms:${var.aws_region}:${data.aws_caller_identity.current.account_id}:key/*"]
    condition {
      test     = "StringEquals"
      variable = "kms:ViaService"
      values   = ["secretsmanager.${var.aws_region}.amazonaws.com"]
    }
  }
  dynamic "statement" {
    for_each = length(var.runtime_bedrock_resource_arns) == 0 ? [] : [1]
    content {
      sid       = "ExplicitlyApprovedBedrockModels"
      actions   = ["bedrock:InvokeModel"]
      resources = var.runtime_bedrock_resource_arns
    }
  }
  dynamic "statement" {
    for_each = var.allow_runtime_aws_evidence ? [1] : []
    content {
      sid = "ExplicitlyApprovedReadOnlyEvidence"
      actions = ["sts:GetCallerIdentity", "ce:GetCostAndUsage", "cloudwatch:GetMetricData",
      "cloudwatch:GetMetricStatistics", "cloudwatch:ListMetrics", "tag:GetResources"]
      resources = ["*"]
    }
  }
}

resource "aws_iam_policy" "runtime_boundary" {
  name   = "${local.name_prefix}-runtime-boundary"
  policy = data.aws_iam_policy_document.runtime_boundary.json
}

variable "application_database_secret_arn" {
  description = "Exact pre-created app password secret ARN also supplied to the pilot root."
  type        = string
  validation {
    condition     = can(regex("^arn:[^:]+:secretsmanager:[^:]+:[0-9]{12}:secret:imperator/.+", var.application_database_secret_arn))
    error_message = "Supply the exact IMPERATOR application credential ARN."
  }
}

variable "runtime_bedrock_resource_arns" {
  description = "Separate bootstrap approval needed before granting model invocation."
  type        = list(string)
  default     = []
  validation {
    condition     = alltrue([for arn in var.runtime_bedrock_resource_arns : can(regex("^arn:[^:]+:bedrock:[^:]+:[0-9]*:(foundation-model|inference-profile|application-inference-profile)/[^*]+$", arn))])
    error_message = "Runtime Bedrock resources must be exact approved model/profile ARNs."
  }
}

variable "allow_runtime_aws_evidence" {
  description = "Separate bootstrap opt-in for read-only evidence APIs."
  type        = bool
  default     = false
}
