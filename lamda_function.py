import json
import boto3

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('StudentRecords')

def lambda_handler(event, context):
    
    if event['httpMethod'] == 'POST':
        # Create a new student record
        student = json.loads(event['body'])
        table.put_item(Item=student)
        return {
            'statusCode': 200,
            'body': json.dumps('Student record added successfully')
        }

    elif event['httpMethod'] == 'GET':
        # Fetch student record by student_id
        student_id = event['queryStringParameters']['student_id'] if event['queryStringParameters'] else None
        response = table.get_item(Key={'student_id': student_id})
        return {
            'statusCode': 200,
            'body': json.dumps(response.get('Item', {}))
        }

    elif event['httpMethod'] == 'PUT':
        # Update student record
        student_id = event['queryStringParameters']['student_id']
        update_data = json.loads(event['body'])
        
        # Update the record
        table.put_item(Item={**update_data, 'student_id': student_id})
        return {
            'statusCode': 200,
            'body': json.dumps('Student record updated successfully')
        }

    elif event['httpMethod'] == 'DELETE':
        # Delete student record
        student_id = event['queryStringParameters']['student_id']
        table.delete_item(Key={'student_id': student_id})
        return {
            'statusCode': 200,
            'body': json.dumps('Student record deleted successfully')
        }
