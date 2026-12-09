mock_provider "aws" {
  mock_data "aws_iam_policy_document" {
    # Schema fixture only: these tests do not simulate IAM authorization.
    defaults = { json = "{\"Version\":\"2012-10-17\",\"Statement\":[{\"Effect\":\"Deny\",\"Action\":\"*\",\"Resource\":\"*\"}]}" }
  }
  mock_data "aws_caller_identity" {
    defaults = {
      account_id = "123456789012"
      arn        = "arn:aws:iam::123456789012:user/terraform-test"
      user_id    = "AIDATEST"
    }
  }

  mock_data "aws_partition" {
    defaults = {
      partition          = "aws"
      dns_suffix         = "amazonaws.com"
      reverse_dns_prefix = "com.amazonaws"
    }
  }
}

run "bootstrap_plan" {
  command = plan

  override_data {
    target = data.aws_iam_policy_document.terraform_state_key
    values = {
      json = "{\"Version\":\"2012-10-17\",\"Statement\":[{\"Effect\":\"Allow\",\"Principal\":{\"AWS\":\"arn:aws:iam::123456789012:root\"},\"Action\":\"kms:*\",\"Resource\":\"*\"}]}"
    }
  }

  variables {
    aws_region                      = "eu-west-1"
    environment                     = "pilot"
    github_owner                    = "Dmillan-dev"
    github_repository               = "ImperatorProyect"
    state_bucket_name               = "imperator-test-123456789012-tfstate"
    application_database_secret_arn = "arn:aws:secretsmanager:eu-west-1:123456789012:secret:imperator/pilot/database-app-Test"
  }

  assert {
    condition     = aws_s3_bucket.terraform_state.force_destroy == false
    error_message = "The state bucket must resist accidental recursive deletion."
  }

  assert {
    condition = alltrue([
      for name, repository in aws_ecr_repository.application :
      repository.name == "imperator/pilot/${name}"
    ])
    error_message = "Bootstrap ECR names must match the immutable paths used by publish/deploy workflows."
  }

  assert {
    condition     = aws_iam_role.github_build.max_session_duration == 3600
    error_message = "GitHub build credentials must remain short lived."
  }

  assert {
    condition     = length(local.runtime_role_arns) == 6 && alltrue([for arn in local.runtime_role_arns : !endswith(arn, "-github-deploy") && !endswith(arn, "-github-build")])
    error_message = "The deployment principal must not manage itself or the publisher role."
  }

  assert {
    condition = alltrue([for s in data.aws_iam_policy_document.deploy.statement :
      !contains(s.actions, "ecs:*") && !contains(s.actions, "elasticloadbalancing:*") && !contains(s.actions, "iam:DeleteRolePermissionsBoundary")
    ])
    error_message = "Broad ECS/ELB and boundary-removal permissions must remain absent."
  }

  assert {
    condition = alltrue([for policy in [data.aws_iam_policy_document.ecs_deploy, data.aws_iam_policy_document.alb_deploy] :
      alltrue([for s in policy.statement : !contains(s.actions, "ecs:*") && !contains(s.actions, "elasticloadbalancing:*")])
    ])
    error_message = "Scoped managed policies must not reintroduce service-wide action wildcards."
  }

  assert {
    condition = alltrue([for s in data.aws_iam_policy_document.deploy.statement :
      s.resources == toset(local.runtime_role_arns) && anytrue([for c in s.condition :
        c.variable == "iam:PassedToService" && c.test == "StringEquals" && toset(c.values) == toset(["ecs-tasks.amazonaws.com"])
      ]) if contains(s.actions, "iam:PassRole")
    ])
    error_message = "PassRole must be constrained to the six runtime roles and ECS tasks."
  }
}
