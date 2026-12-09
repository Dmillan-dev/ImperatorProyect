mock_provider "aws" {
  override_during = plan
  mock_data "aws_iam_policy_document" {
    # Valid JSON schema fixture, not an IAM authorization simulation.
    defaults = { json = "{\"Version\":\"2012-10-17\",\"Statement\":[{\"Effect\":\"Deny\",\"Action\":\"*\",\"Resource\":\"*\"}]}" }
  }
  mock_data "aws_availability_zones" {
    defaults = {
      names = ["eu-west-1a", "eu-west-1b", "eu-west-1c"]
    }
  }

  mock_data "aws_partition" {
    defaults = {
      partition          = "aws"
      dns_suffix         = "amazonaws.com"
      reverse_dns_prefix = "com.amazonaws"
    }
  }

  mock_resource "aws_db_instance" {
    defaults = {
      address  = "imperator-test.abcdefghijkl.eu-west-1.rds.amazonaws.com"
      port     = 5432
      endpoint = "imperator-test.abcdefghijkl.eu-west-1.rds.amazonaws.com:5432"
      master_user_secret = [{
        kms_key_id    = "arn:aws:kms:eu-west-1:123456789012:key/00000000-0000-0000-0000-000000000000"
        secret_arn    = "arn:aws:secretsmanager:eu-west-1:123456789012:secret:rds!db-test"
        secret_status = "active"
      }]
    }
  }
}


variables {
  aws_region                 = "eu-west-1"
  expected_account_id        = "123456789012"
  environment                = "pilot"
  allowed_https_egress_cidrs = ["203.0.113.10/32"]

  domain_name     = "imperator.example.com"
  route53_zone_id = "Z0123456789EXAMPLE"
  certificate_arn = "arn:aws:acm:eu-west-1:123456789012:certificate/00000000-0000-0000-0000-000000000000"

  backend_image_uri        = "123456789012.dkr.ecr.eu-west-1.amazonaws.com/imperator/pilot/backend@sha256:aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"
  frontend_image_uri       = "123456789012.dkr.ecr.eu-west-1.amazonaws.com/imperator/pilot/frontend@sha256:bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb"
  migration_image_uri      = "123456789012.dkr.ecr.eu-west-1.amazonaws.com/imperator/pilot/migration@sha256:cccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccc"
  database_admin_image_uri = "123456789012.dkr.ecr.eu-west-1.amazonaws.com/imperator/pilot/database-admin@sha256:dddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddd"

  application_database_secret_arn  = "arn:aws:secretsmanager:eu-west-1:123456789012:secret:imperator/pilot/database-app-Test"
  runtime_permissions_boundary_arn = "arn:aws:iam::123456789012:policy/imperator-pilot-runtime-boundary"

  jwt_issuer_uri  = "https://identity.example.com/realms/imperator"
  jwt_jwk_set_uri = "https://identity.example.com/realms/imperator/protocol/openid-connect/certs"


  monthly_budget_usd = 130
  budget_alert_email = "operator@example.com"
  activate_services  = false
}

run "optional_providers_default_off" {
  command = plan
  assert {
    condition     = length(aws_iam_role_policy.bedrock) == 0 && length(aws_iam_role_policy.aws_evidence) == 0
    error_message = "The default pilot must grant neither Bedrock nor evidence API permissions."
  }
  assert {
    condition     = alltrue([for e in jsondecode(aws_ecs_task_definition.backend.container_definitions)[0].environment : e.value == "false" if contains(["IMPERATOR_BEDROCK_ENABLED", "IMPERATOR_AWS_ENABLED"], e.name)])
    error_message = "Optional providers must also be disabled in application environment."
  }
}

run "enabled_bedrock_requires_explicit_inputs" {
  command = plan
  variables { bedrock_enabled = true }
  expect_failures = [var.bedrock_model_id, var.bedrock_invoke_resource_arns]
}
