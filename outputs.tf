output "s3_bucket_name" {
  value = module.s3.s3_bucket_id
}

output "cloudfront_domain" {
  value = module.cloudfront.cdn_domain_name
}
