# AWS EBS gp3 to gp2 Compliance Automation using AWS Lambda

## Project Overview

This project demonstrates how to automate AWS EBS volume compliance using AWS Lambda, Python, IAM, and Amazon EventBridge.

Many organizations enforce infrastructure standards and compliance policies. In this project, the organization requires all EBS volumes to use the **gp2** storage type. If a user accidentally creates a **gp3** volume, the automation detects it and automatically converts it to gp2.

This project was built as a beginner-friendly AWS automation solution and demonstrates real-world cloud governance and compliance concepts.

---

# Objective

Automatically detect Amazon EBS volumes with the gp3 storage type and convert them to gp2 without manual intervention.

---

# Solution Architecture

```text
Amazon EventBridge (Scheduled Every 5 Minutes)
                    │
                    ▼
            AWS Lambda (Python)
                    │
                    ▼
          Describe EBS Volumes
                    │
                    ▼
           Detect gp3 Volumes
                    │
                    ▼
         Convert gp3 Volume to gp2
                    │
                    ▼
          CloudWatch Execution Logs
```

---

# AWS Services Used

| Service            | Purpose                         |
| ------------------ | ------------------------------- |
| AWS Lambda         | Executes Python automation code |
| Amazon EventBridge | Triggers Lambda on a schedule   |
| Amazon EC2 / EBS   | Provides storage volumes        |
| IAM                | Grants permissions to Lambda    |
| Amazon CloudWatch  | Stores Lambda execution logs    |

---

# Prerequisites

Before starting this project, ensure you have:

## AWS Account

An active AWS account with access to:

* AWS Lambda
* IAM
* EventBridge
* EC2
* CloudWatch

## Basic Knowledge

Basic understanding of:

* AWS Console
* EC2 and EBS
* Python programming
* IAM permissions

## Required Permissions

The AWS user should have permission to:

* Create Lambda functions
* Create EventBridge rules
* Create IAM policies
* View EC2 volumes

---

# Project Implementation

## Step 1: Create AWS Lambda Function

1. Log in to AWS Console.
2. Search for **Lambda**.
3. Click **Create Function**.
4. Select **Author from Scratch**.

Configure:

| Setting       | Value       |
| ------------- | ----------- |
| Function Name | gp3-to-gp2  |
| Runtime       | Python 3.12 |
| Architecture  | x86_64      |

5. Click **Create Function**.

---

## Step 2: Add Python Code

Replace the default Lambda code with the following:

```python
import boto3

ec2 = boto3.client('ec2')

def lambda_handler(event, context):

    print("Checking for gp3 volumes...")

    response = ec2.describe_volumes()

    for volume in response['Volumes']:

        volume_id = volume['VolumeId']
        volume_type = volume['VolumeType']

        print(f"{volume_id}: {volume_type}")

        if volume_type == 'gp3':

            ec2.modify_volume(
                VolumeId=volume_id,
                VolumeType='gp2'
            )

            print(f"Converted {volume_id} to gp2")
```

Click **Deploy**.

---

## Step 3: Configure IAM Permissions

The Lambda function requires permissions to read and modify EBS volumes.

### Open Lambda Permissions

1. Open Lambda Function.
2. Select **Configuration**.
3. Click **Permissions**.
4. Click the execution role.

### Create Inline Policy

1. Click **Add Permissions**.
2. Select **Create Inline Policy**.
3. Choose the **JSON** tab.
4. Paste the following policy:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
        "ec2:DescribeVolumes",
        "ec2:ModifyVolume"
      ],
      "Resource": "*"
    }
  ]
}
```

5. Click **Next**.
6. Name the policy:

```text
EBSVolumePolicy
```

7. Click **Create Policy**.

---

## Step 4: Create EventBridge Schedule

The Lambda function must run automatically.

### Add Trigger

1. Open the Lambda function.
2. In Function Overview click **Add Trigger**.
3. Select **EventBridge (CloudWatch Events)**.

### Configure Rule

Choose:

```text
Create a new rule
```

Configuration:

| Setting             | Value               |
| ------------------- | ------------------- |
| Rule Name           | gp3-schedule-rule   |
| Rule Type           | Schedule Expression |
| Schedule Expression | rate(5 minutes)     |

Click **Add**.

This will execute the Lambda function every 5 minutes.

---

# Testing the Automation

## Create a Non-Compliant Volume

1. Open EC2 Console.
2. Navigate to:

```text
EC2 → Volumes → Create Volume
```

3. Configure:

| Setting     | Value  |
| ----------- | ------ |
| Volume Type | gp3    |
| Size        | 10 GiB |

4. Click **Create Volume**.

---

## Wait for Automation

Wait approximately:

```text
5 minutes
```

for EventBridge to trigger the Lambda function.

---

## Verify Conversion

Refresh the EBS Volumes page.

Expected result:

```text
Before: gp3
After : gp2
```

The automation successfully converts the volume type.

---

# Monitoring and Logs

To monitor execution:

1. Open Lambda.
2. Select **Monitor**.
3. Click **View CloudWatch Logs**.

Example log output:

```text
Checking for gp3 volumes...
vol-1234567890abcdef : gp3
Converted vol-1234567890abcdef to gp2
```

---

# Project Outcome

The solution successfully:

* Detects gp3 EBS volumes.
* Converts gp3 volumes to gp2 automatically.
* Runs every 5 minutes without manual intervention.
* Uses a serverless architecture.
* Enforces organizational storage compliance.

---

# Skills Demonstrated

This project demonstrates hands-on experience with:

* AWS Lambda
* Python Automation
* boto3 SDK
* Amazon EBS
* IAM Policies
* Amazon EventBridge
* CloudWatch Logs
* Cloud Governance
* Compliance Automation
* Serverless Computing
* DevOps Fundamentals

---

# Future Enhancements

Potential improvements include:

* Amazon SNS email notifications
* Slack integration
* Multi-region support
* AWS Config compliance checks
* CloudTrail event-driven architecture
* Automated compliance reporting dashboard

---

# Conclusion

This project provides a simple yet effective cloud automation solution that ensures AWS EBS storage compliance. By leveraging AWS Lambda, EventBridge, IAM, and Python, the organization can automatically identify and remediate non-compliant gp3 volumes, reducing manual effort and improving governance across the AWS environment.

---

## Author

**Althaf Muhammed Paracheri**

AWS | Python | DevOps | Cloud Automation
