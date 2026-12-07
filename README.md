\# Level 2 REST API Project



\## Project Description

This project is a REST API developed using Python and FastAPI. It performs CRUD operations (Create, Read, Update and Delete) on Items.



\## Technologies Used

\- Python

\- FastAPI

\- Uvicorn

\- JSON



\## API Endpoints



| HTTP Method | Endpoint | Description |

|---|---|---|

| GET | /items | Get all items |

| GET | /items/{item\_id} | Get one item |

| POST | /items | Create a new item |

| PUT | /items/{item\_id} | Update an existing item |

| DELETE | /items/{item\_id} | Delete an item |

| GET | / | Home route |



\## Features

1\. GET, POST, PUT and DELETE operations.

2\. JSON request and response.

3\. Correct HTTP status codes.

4\. 404 error handling for missing records.



\## How to Run the Project



1\. Install Python.

2\. Create a virtual environment:



&#x20;  `python -m venv venv`



3\. Activate the environment:



&#x20;  `venv\\Scripts\\activate`



4\. Install the required packages:



&#x20;  `python -m pip install -r requirements.txt`



5\. Start the server:



&#x20;  `python -m uvicorn main:app --reload`



6\. Open Swagger documentation:



&#x20;  `http://127.0.0.1:8000/docs`



\## Storage

The project uses temporary in-memory storage. Data is reset when the server restarts.



\## Conclusion

This project demonstrates the four standard REST API operations using FastAPI, JSON communication and proper error handling.

