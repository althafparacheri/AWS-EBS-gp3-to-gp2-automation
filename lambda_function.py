import boto3

ec2 = boto3.client("ec2")

def lambda_handler(event, context):
    print("Checking for gp3 EBS volumes...")

    response = ec2.describe_volumes()

    for volume in response["Volumes"]:
        volume_id = volume["VolumeId"]
        volume_type = volume["VolumeType"]

        print(f"Volume ID: {volume_id}, Type: {volume_type}")

        if volume_type == "gp3":
            print(f"Converting {volume_id} from gp3 to gp2")

            ec2.modify_volume(
                VolumeId=volume_id,
                VolumeType="gp2"
            )

            print(f"Successfully converted {volume_id} to gp2")
            