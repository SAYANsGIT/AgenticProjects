import boto3

# Connect to Bedrock
bedrock = boto3.client('bedrock', region_name='ap-south-1')

# Ask for all Anthropic models
print("--- VALID MODEL IDs ---")
response = bedrock.list_foundation_models(byProvider='Anthropic')
for model in response['modelSummaries']:
    print(model['modelId'])
print("-----------------------")
