from langchain_aws import ChatBedrock

# 1. Choosing model and region 
llm = ChatBedrock(
    model_id="apac.amazon.nova-pro-v1:0", 
    region_name="ap-south-1" 
)

# 2. Send a test message
response = llm.invoke("Hello nova, are you receiving me from the EC2 instance in ap-south-1?")

# 3. Print the response
print(response.content)
