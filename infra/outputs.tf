output "site_bucket_name" {
  value = aws_s3_bucket.site_bucket.id
}

output "cloudfront_domain" {
  value = aws_cloudfront_distribution.site.domain_name
}
