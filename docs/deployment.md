# Deployment and validation

These supporting files are sanitized reconstructions, not verbatim exports of the assessment code. They have not been redeployed or integration-tested. The original infrastructure was decommissioned.

1. In eu-north-1 create VPC 10.0.0.0/16 and public/private subnets 10.0.1.0/24 and 10.0.2.0/24. Attach IGW and public default route; private route table has no internet default route.
2. Launch two t3.micro instances. Bastion has public IP; restrict SSH to administrator /32. Private instance has no public IP; allow SSH only from bastion security group.
3. Create private S3 bucket with public access blocked. Associate S3 gateway endpoint with private route table. Attach EC2 role with EC2 trust policy and configured example policy. Ensure AWS CLI is installed before isolating instance.
4. Install scripts under /usr/local/bin with executable permissions. Install service under /etc/systemd/system; run systemctl daemon-reload and systemctl enable --now data-generator.service. Install configured cron file under /etc/cron.d/backup with mode 0644.
5. Create DynamoDB backup-log table with String partition key backup_id (example schema). Create Python Lambda with handler lambda_function.lambda_handler, execution role trusting Lambda, scoped audit policy and AWSLambdaBasicExecutionRole for logs. Configure AUDIT_TABLE. Allow S3 to invoke Lambda scoped to bucket and account; configure ObjectCreated notification with backups/ prefix and .tar.gz suffix.
6. Validate SSH via ProxyJump, backup upload, denied delete, private internet timeout, DynamoDB entries and CloudWatch logs. Upload event records do not prove restore integrity; separately test restoration.
7. Configure AWS Budget email alerts. Remove resources when finished; budget alerts are not spending caps.

## Troubleshooting
- SSH timeout: check source IP, bastion security group, public route and private SG reference.
- S3 timeout: check endpoint association, region, DNS, outbound HTTPS and endpoint policy.
- AccessDenied: check role attachment, bucket policy and scoped resource ARN.
- Missing audit: check notification filters, Lambda resource policy, execution logs and table key schema.

See the Medium article linked in the main README for historical implementation details.
