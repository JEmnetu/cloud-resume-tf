output "site_bucket_name" {
  value = aws_s3_bucket.site_bucket.id
}

output "cloudfront_domain" {
  value = aws_cloudfront_distribution.site.domain_name
}

output "name_servers" {
  value = aws_route53_zone.site.name_servers
}

output "api_url" {
  value = "${aws_apigatewayv2_stage.default.invoke_url}count"
}

output "distribution_id" {
  value = aws_cloudfront_distribution.site.id
}

output "github_actions_role_arn" {
  value = aws_iam_role.github_actions.arn
}
