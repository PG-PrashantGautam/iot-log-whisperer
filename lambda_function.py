import boto3
import time
import json

logs_client = boto3.client('logs')

def lambda_handler(event, context):
    # Extract parameters from the Bedrock Agent request
    agent = event['agent']
    actionGroup = event['actionGroup']
    function = event['function']
    parameters = event.get('parameters', [])
    
    # Setup your CloudWatch Query
    log_group = 'AWSIotLogsV2'
    query = "fields @timestamp, @message | filter @message like /Disconnect/ | sort @timestamp desc | limit 20"
    
    try:
        # Start the CloudWatch Logs Insights Query
        start_query_response = logs_client.start_query(
            logGroupName=log_group,
            startTime=int((time.time() - 3600) * 1000), # Last 1 hour
            endTime=int(time.time() * 1000),
            queryString=query
        )
        
        query_id = start_query_response['queryId']
        response = None
        
        # Wait for the query to complete
        while response == None or response['status'] == 'Running':
            time.sleep(1)
            response = logs_client.get_query_results(queryId=query_id)
            
        result_string = json.dumps(response['results'])
        
    except Exception as e:
        result_string = f"Error querying logs: {str(e)}"

    # Return the data in the exact format Bedrock expects
    responseBody =  {
        "TEXT": {
            "body": result_string
        }
    }
    
    action_response = {
        'actionGroup': actionGroup,
        'function': function,
        'functionResponse': {
            'responseBody': responseBody
        }
    }
    
    dummy_function_response = {'response': action_response, 'messageVersion': event['messageVersion']}
    return dummy_function_response
