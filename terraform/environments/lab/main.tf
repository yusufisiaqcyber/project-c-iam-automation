data "aws_iam_policy_document" "sample_trust" {
  statement {
    effect  = "Allow"
    actions = ["sts:AssumeRole"]

    principals {
      type        = "Service"
      identifiers = ["https://amazonaws.com"]
    }
  }
}

module "sample_workload_role" {
  source             = "../../modules/iam-role"
  role_name          = "project-c-sample-workload-role"
  assume_role_policy = data.aws_iam_policy_document.sample_trust.json
}
