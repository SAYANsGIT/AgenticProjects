from langchain_aws import ChatBedrock

# 1. Choosing model and region 
llm = ChatBedrock(
    model_id="apac.anthropic.claude-3-5-sonnet-20241022-v2:0", 
    region_name="ap-south-1" 
)

# 2. Send a test message
response = llm.invoke("Hello Claude, are you receiving me from the EC2 instance in ap-south-1?")

# 3. Print the response
print(response.content)
