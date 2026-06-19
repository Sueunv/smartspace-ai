resource "aws_ecr_repository" "app_repo" {
  name         = "smartspace-ai"
  force_delete = true
}
