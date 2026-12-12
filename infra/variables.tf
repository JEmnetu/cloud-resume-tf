variable "aws_region" {
  type    = string
  default = "us-east-1"
}

variable "project_name" {
  type    = string
  default = "Cloud Resume Challenge"
}

variable "site_domain" {
  type    = string
  default = "resume.jhabte.dev"
}

variable "environment" {
  type    = string
  default = "Dev"
}

variable "github_repo" {
  type    = string
  default = "JEmnetu/cloud-resume-tf"
}
