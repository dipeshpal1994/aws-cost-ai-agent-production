
import boto3
def assume_role(role_arn):
    sts = boto3.client('sts')
    return sts.assume_role(RoleArn=role_arn, RoleSessionName='cost-agent')
