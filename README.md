# Assignment 1 - Screenshots

This folder contains screenshots related to Assignment 2.

---

## Screenshots

### POST Operation
![Screenshot 2025-09-17 225758](https://github.com/AniketSarrin/CMPE_272_Assignement_2/blob/main/pics/Screenshot%202025-09-17%20225758.png)

### Dynamo DB After Making Entries
![Screenshot 2025-09-17 225732](https://github.com/AniketSarrin/CMPE_272_Assignement_2/blob/main/pics/Screenshot%202025-09-17%20225732.png)

### GET Operation
![Screenshot 2025-09-17 225847](https://github.com/AniketSarrin/CMPE_272_Assignement_2/blob/main/pics/Screenshot%202025-09-17%20225847.png)

### DELETE Operation
![Screenshot 2025-09-17 231621](https://github.com/AniketSarrin/CMPE_272_Assignement_2/blob/main/pics/Screenshot%202025-09-17%20231621.png)

### Dynamo DB After Delete Operation
![Screenshot 2025-09-17 231650](https://github.com/AniketSarrin/CMPE_272_Assignement_2/blob/main/pics/Screenshot%202025-09-17%20231650.png)

### PUT Operation
![Screenshot 2025-09-17 231851](https://github.com/AniketSarrin/CMPE_272_Assignement_2/blob/main/pics/Screenshot%202025-09-17%20231851.png)

### Dynamo DB After Put Operation
![Screenshot 2025-09-17 231908](https://github.com/AniketSarrin/CMPE_272_Assignement_2/blob/main/pics/Screenshot%202025-09-17%20231908.png)

### Reflection

1.Faced issues with Lambda event payload not having httpMethod → learned the need for Lambda Proxy Integration in API Gateway.

2.Got AccessDeniedException from DynamoDB → fixed by attaching the right IAM role/policy.

3.Learned how partition keys (student_id) make DynamoDB queries efficient.

4.Tested CRUD operations through Postman, which helped me see how API Gateway, Lambda, and DynamoDB connect.

Overall, gained practical experience in setting up a serverless application and handling common AWS errors.

Takeaway: This project showed me how powerful AWS Lambda and DynamoDB are together for building scalable, serverless applications without managing servers or complex infrastructure.







