
import boto3
ce = boto3.client('ce')

def get_cost(start,end):
    return ce.get_cost_and_usage(
        TimePeriod={'Start':start,'End':end},
        Granularity='DAILY',
        Metrics=['UnblendedCost'],
        GroupBy=[{'Type':'DIMENSION','Key':'SERVICE'}]
    )
