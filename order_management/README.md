
- python manage.py runserver to run the project
- To register - "http://127.0.0.1:8000/api/register/"
- You can choose the role Admin or Customer while register
- To login - "http://127.0.0.1:8000/api/login/"
- You will get two tokens "refresh" and "access" copy the "access" key
- Then open "Postman"
- Click "new" -> "Http" on screen
- Then select "Header" 
- Key: Authorization, Value: Bearer <your_access_token>
- Key: Content-Type, Value: application/json

CUSTOMER

- To view products = Method: GET,  "http://127.0.0.1:8000/api/products/"
- To order products = Method: POST,  "http://127.0.0.1:8000/api/products/"
JSON {
  "items": [
    {
      "product_id": 1,
      "orderQuantity": 2
    }
  ]
}

- To view orders = Method: GET,  "http://127.0.0.1:8000/api/orders/"

ADMIN

- To view users = Method: GET,  "http://127.0.0.1:8000/api/users/"
- To delete all users = Method: DELETE,  "http://127.0.0.1:8000/api/delete/"
- To delete selected users = Method: DELETE,  "http://127.0.0.1:8000/api/delete-selected/"
JSON {
  "ids": [3, 4]
}

- To view products = Method: GET,  "http://127.0.0.1:8000/api/products/"
- To add products = Method: POST,  "http://127.0.0.1:8000/api/products/"
JSON {
  "title": "iPhone 14",
  "productPrice": 80000,
  "productQuantity": 10
}

- To update product = Method: PUT,  "http://127.0.0.1:8000/api/products/{id}/"
- To delete product = Method: DELETE,  "http://127.0.0.1:8000/api/products/{id}/"
- To increase product quantity = Method: POST,  "http://127.0.0.1:8000/api/products/{id}/increase/"
JSON {
    "quantity": 5
}

- To decrease product quantity = Method: POST,  "http://127.0.0.1:8000/api/products/{id}/decrease/"
JSON {
    "quantity": 5
}

- To view orders = Method: GET,  "http://127.0.0.1:8000/api/orders/"
- To delete selected orders = Method: GET,  "http://127.0.0.1:8000/api/orders/{id}/delete/"
JSON {
  "ids": [2, 3]
}



JSON FOR

The JSON code should be paste on "body" -> "raw'