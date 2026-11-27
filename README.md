# Secure AWS Backup & Audit System

![AWS](https://img.shields.io/badge/AWS-Cloud-FF9900?logo=amazonwebservices)
![Linux](https://img.shields.io/badge/Linux-Ubuntu-E95420?logo=ubuntu)
![Python](https://img.shields.io/badge/Python-Lambda-3776AB?logo=python)
![Bash](https://img.shields.io/badge/Bash-Automation-4EAA25?logo=gnubash)
![License](https://img.shields.io/badge/License-MIT-green)

## Project Overview

A secure, automated backup and event-driven audit system
built on Amazon Web Services (AWS).

The project demonstrates how a private application server
can generate data, perform scheduled backups, and maintain
an automated audit trail without direct internet access
or a NAT Gateway.

Originally developed as part of my Cloud Engineering
program at AltSchool Africa, this project demonstrates
practical skills in cloud infrastructure, networking,
Linux automation, security, and serverless computing.

## Architecture

```mermaid
flowchart LR

    ADMIN["Administrator"]

    subgraph VPC["AWS VPC | 10.0.0.0/16"]
        direction TB

        IGW["Internet Gateway"]

        subgraph PUB["Public Subnet | 10.0.1.0/24"]
            B["EC2 Bastion Host<br/>t3.micro"]
            RT1["Public Route Table<br/>0.0.0.0/0 → IGW"]
        end

        subgraph PRIV["Private Subnet | 10.0.2.0/24"]
            C["EC2 Application Server<br/>t3.micro · No Public IP"]
            D["Systemd Data Generator"]
            E["Bash Backup Script<br/>Cron: Every 10 Minutes"]
            RT2["Private Route Table<br/>Local + S3 Endpoint"]
        end

        EP["S3 Gateway VPC Endpoint"]

        IGW --- RT1
        RT1 --- B
        B -->|SSH ProxyJump| C
        C --> D
        D -->|Application Logs| E
        E --> RT2
        RT2 --> EP
    end

    subgraph SERVICES["AWS Managed Services"]
        direction TB
        S3["Amazon S3<br/>Backup Archives"]
        L["AWS Lambda<br/>altschool-backup-audit"]
        DB["Amazon DynamoDB<br/>backup-log"]
        CW["Amazon CloudWatch<br/>Execution Logs"]

        S3 -->|ObjectCreated| L
        L -->|PutItem| DB
        L -->|Logs| CW
    end

    subgraph GOVERNANCE["Security and Cost Governance"]
        IAM["IAM Least Privilege"]
        BUD["AWS Budgets"]
        EMAIL["Email Cost Alerts"]
        BUD --> EMAIL
    end

    ADMIN -->|Restricted SSH 22| B
    EP -->|Private Backup Upload| S3
    IAM -.-> C
    IAM -.-> L

    classDef compute fill:#FF9900,stroke:#C77700,color:#111
    classDef storage fill:#3F8624,stroke:#285B17,color:#fff
    classDef network fill:#693CC5,stroke:#512DA8,color:#fff
    classDef database fill:#4053D6,stroke:#283593,color:#fff
    classDef monitoring fill:#C2185B,stroke:#880E4F,color:#fff
    classDef process fill:#334155,stroke:#64748B,color:#fff

    class B,C,L compute
    class S3 storage
    class IGW,EP,RT1,RT2 network
    class DB database
    class CW,BUD monitoring
    class D,E,IAM,EMAIL,ADMIN process
```

## Technology Stack

| Technology | Purpose |
|---|---|
| Amazon VPC | Network isolation |
| Amazon EC2 | Bastion and application servers |
| Amazon S3 | Backup storage |
| VPC Gateway Endpoint | Private S3 connectivity |
| AWS Lambda | Event-driven audit processing |
| Amazon DynamoDB | Backup audit records |
| AWS IAM | Least-privilege access control |
| Amazon CloudWatch | Logging and monitoring |
| AWS Budgets | Cost monitoring |
| Ubuntu Linux | Server operating system |
| Bash | Backup automation |
| Python | Serverless audit function |
| Cron | Scheduled backup execution |
| Systemd | Continuous data generation |

## Key Features

- Custom VPC with public and private subnets.
- Secure administrative access through a bastion host.
- Private application server without a public IP address.
- Continuous application log generation using systemd.
- Automated backups scheduled every 10 minutes.
- Private S3 access through a Gateway VPC Endpoint.
- Event-driven backup auditing using AWS Lambda.
- Audit record persistence in DynamoDB.
- Least-privilege IAM permissions.
- CloudWatch logging and AWS budget alerts.
- No NAT Gateway required.

## Network Configuration

| Resource | Configuration |
|---|---|
| AWS Region | eu-north-1 (Stockholm) |
| VPC CIDR | 10.0.0.0/16 |
| Public Subnet | 10.0.1.0/24 |
| Private Subnet | 10.0.2.0/24 |
| Public Internet Access | Internet Gateway |
| Private S3 Access | Gateway VPC Endpoint |
| NAT Gateway | Not used |

## Backup and Audit Workflow

1. A systemd service generates application logs.
2. A cron job executes the backup script every 10 minutes.
3. The script compresses application data into an archive.
4. The archive is uploaded to Amazon S3 through the
   Gateway VPC Endpoint.
5. An S3 ObjectCreated event invokes AWS Lambda.
6. Lambda processes the event and writes an audit
   record to DynamoDB.
7. CloudWatch captures Lambda execution logs.

## Security Implementation

The architecture follows defense-in-depth and
least-privilege principles.

- SSH access to the bastion is restricted to an
  authorized administrator IP address.
- Private server SSH access is restricted to the
  bastion security group.
- The application server has no public IP address.
- General internet access from the private subnet
  is unavailable.
- EC2 accesses S3 using an IAM role instead of
  hardcoded credentials.
- The backup role does not have S3 deletion permissions.
- Lambda uses a dedicated execution role with
  DynamoDB write permissions.

## Testing and Validation

| Test | Result |
|---|---|
| Authorized bastion SSH access | Passed |
| Unauthorized bastion SSH access blocked | Passed |
| Private server access through bastion | Passed |
| Continuous application data generation | Passed |
| Scheduled backup execution | Passed |
| Private S3 connectivity | Passed |
| General internet access restriction | Passed |
| Unauthorized S3 deletion blocked | Passed |
| S3 event-triggered Lambda execution | Passed |
| DynamoDB audit record creation | Passed |
| CloudWatch execution logging | Passed |
| AWS budget configuration | Passed |

## Challenges and Solutions

### SSH Connectivity

Encountered SSH connection timeouts while accessing
the private application server.

Resolved the issue by reviewing security group rules,
route table associations, and SSH ProxyJump configuration.

### Private S3 Connectivity

The private server required access to S3 without
general internet connectivity.

Implemented an S3 Gateway VPC Endpoint associated
with the private route table.

### IAM Permissions

Validated that the backup server could upload files
while unauthorized deletion operations were denied.

This reinforced the importance of least-privilege
access and testing security controls.

## Cost Optimization

- Used small EC2 instances.
- Avoided NAT Gateway charges.
- Used event-driven serverless processing.
- Configured AWS Budgets for cost monitoring.
- Removed project resources after validation.

## Repository Roadmap

The following supporting files will be added:

- `architecture/` - Infrastructure architecture
- `scripts/` - Backup and data generation scripts
- `lambda/` - Python audit function
- `iam/` - IAM policy examples
- `screenshots/` - Sanitized implementation evidence
- `docs/` - Deployment and troubleshooting documentation

## Project Status

- Infrastructure implementation: Completed
- Security validation: Completed
- Backup automation: Completed
- Serverless auditing: Completed
- Resource cleanup: Completed
- AltSchool assessment: Submitted
- GitHub supporting files: In progress

The AWS infrastructure was decommissioned after
successful validation. This repository documents
the implementation rather than a live hosted service.

## Technical Article

Read the detailed implementation, challenges,
and troubleshooting process on Medium:

[Building a Secure AWS Backup and Audit System -
What I Built, What Broke, and How I Fixed It](https://medium.com/@lyowika/building-a-secure-aws-backup-and-audit-system-what-i-built-what-broke-and-how-i-fixed-it-de7c31369a05)

## Skills Demonstrated

- Cloud Engineering
- AWS Networking
- Linux System Administration
- Infrastructure Security
- Bash Scripting
- Python
- Serverless Architecture
- Infrastructure Troubleshooting
- Cloud Cost Optimization

## Author

**Leniency Yowika (LEad)**

Cloud Engineering | Backend Development |
Instrumentation and Controls Engineering

- [GitHub](https://github.com/Lyowika7)
- [LinkedIn](https://www.linkedin.com/in/leniency-yowika-62b899367/)
- [Medium](https://medium.com/@lyowika)

## License

This project is licensed under the MIT License.
