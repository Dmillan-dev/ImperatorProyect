locals {
  regional_arn = "arn:${data.aws_partition.current.partition}"
  ecs_prefix   = "${local.regional_arn}:ecs:${var.aws_region}:${data.aws_caller_identity.current.account_id}"
  alb_prefix   = "${local.regional_arn}:elasticloadbalancing:${var.aws_region}:${data.aws_caller_identity.current.account_id}"
}

data "aws_iam_policy_document" "ecs_deploy" {
  statement {
    sid = "ManageOnlyPilotEcsResources"
    actions = [
      "ecs:CreateCluster", "ecs:DeleteCluster", "ecs:DescribeClusters",
      "ecs:UpdateCluster", "ecs:UpdateClusterSettings", "ecs:PutClusterCapacityProviders",
      "ecs:CreateService", "ecs:DeleteService", "ecs:DescribeServices", "ecs:UpdateService",
      "ecs:DescribeTaskDefinition", "ecs:DeregisterTaskDefinition", "ecs:DeleteTaskDefinitions",
      "ecs:DescribeTasks", "ecs:StopTask",
      "ecs:TagResource", "ecs:UntagResource", "ecs:ListTagsForResource",
    ]
    resources = [
      "${local.ecs_prefix}:cluster/${local.name_prefix}",
      "${local.ecs_prefix}:service/${local.name_prefix}/*",
      "${local.ecs_prefix}:task/${local.name_prefix}/*",
      "${local.ecs_prefix}:task-definition/${local.name_prefix}-backend:*",
      "${local.ecs_prefix}:task-definition/${local.name_prefix}-frontend:*",
      "${local.ecs_prefix}:task-definition/${local.name_prefix}-migration:*",
      "${local.ecs_prefix}:task-definition/${local.name_prefix}-database-permissions:*",
    ]
  }
  statement {
    sid       = "RunOnlyPilotDatabaseJobs"
    actions   = ["ecs:RunTask"]
    resources = ["${local.ecs_prefix}:task-definition/${local.name_prefix}-migration:*", "${local.ecs_prefix}:task-definition/${local.name_prefix}-database-permissions:*"]
    condition {
      test     = "ArnEquals"
      variable = "ecs:cluster"
      values   = ["${local.ecs_prefix}:cluster/${local.name_prefix}"]
    }
  }
  statement {
    sid       = "RegisterTaggedTaskDefinitions"
    actions   = ["ecs:RegisterTaskDefinition"]
    resources = ["*"] # Registration does not support a pre-existing task ARN.
    condition {
      test     = "StringEquals"
      variable = "aws:RequestTag/Application"
      values   = ["imperator"]
    }
    condition {
      test     = "StringEquals"
      variable = "aws:RequestTag/Environment"
      values   = [var.environment]
    }
    condition {
      test     = "StringEquals"
      variable = "aws:RequestedRegion"
      values   = [var.aws_region]
    }
  }
}

data "aws_iam_policy_document" "alb_deploy" {
  statement {
    sid = "ManageOnlyPilotLoadBalancing"
    actions = [
      "elasticloadbalancing:CreateLoadBalancer", "elasticloadbalancing:DeleteLoadBalancer",
      "elasticloadbalancing:ModifyLoadBalancerAttributes", "elasticloadbalancing:SetSecurityGroups",
      "elasticloadbalancing:SetSubnets", "elasticloadbalancing:SetIpAddressType",
      "elasticloadbalancing:CreateTargetGroup", "elasticloadbalancing:DeleteTargetGroup",
      "elasticloadbalancing:ModifyTargetGroup", "elasticloadbalancing:ModifyTargetGroupAttributes",
      "elasticloadbalancing:CreateListener", "elasticloadbalancing:DeleteListener",
      "elasticloadbalancing:ModifyListener", "elasticloadbalancing:ModifyListenerAttributes",
      "elasticloadbalancing:CreateRule", "elasticloadbalancing:DeleteRule",
      "elasticloadbalancing:ModifyRule", "elasticloadbalancing:SetRulePriorities",
      "elasticloadbalancing:AddTags", "elasticloadbalancing:RemoveTags",
    ]
    resources = [
      "${local.alb_prefix}:loadbalancer/app/${local.name_prefix}/*",
      "${local.alb_prefix}:targetgroup/${local.name_prefix}-*/*",
      "${local.alb_prefix}:listener/app/${local.name_prefix}/*/*",
      "${local.alb_prefix}:listener-rule/app/${local.name_prefix}/*/*/*",
    ]
  }
  statement {
    sid = "ReadLoadBalancerConfiguration"
    actions = [
      "elasticloadbalancing:DescribeLoadBalancers", "elasticloadbalancing:DescribeLoadBalancerAttributes",
      "elasticloadbalancing:DescribeListeners", "elasticloadbalancing:DescribeListenerAttributes",
      "elasticloadbalancing:DescribeListenerCertificates", "elasticloadbalancing:DescribeRules",
      "elasticloadbalancing:DescribeTags", "elasticloadbalancing:DescribeTargetGroups",
      "elasticloadbalancing:DescribeTargetGroupAttributes", "elasticloadbalancing:DescribeTargetHealth",
    ]
    resources = ["*"] # ELB Describe operations do not support resource-level permissions.
    condition {
      test     = "StringEquals"
      variable = "aws:RequestedRegion"
      values   = [var.aws_region]
    }
  }
}

# Keep these out of the role's 10,240-byte aggregate inline-policy quota.
resource "aws_iam_policy" "ecs_deploy" {
  name   = "${local.name_prefix}-ecs-deploy"
  policy = data.aws_iam_policy_document.ecs_deploy.json
}
resource "aws_iam_policy" "alb_deploy" {
  name   = "${local.name_prefix}-alb-deploy"
  policy = data.aws_iam_policy_document.alb_deploy.json
}
resource "aws_iam_role_policy_attachment" "ecs_deploy" {
  role       = aws_iam_role.github_deploy.name
  policy_arn = aws_iam_policy.ecs_deploy.arn
}
resource "aws_iam_role_policy_attachment" "alb_deploy" {
  role       = aws_iam_role.github_deploy.name
  policy_arn = aws_iam_policy.alb_deploy.arn
}
