from flask import Flask, jsonify

app = Flask(__name__)

employees = [
    {
        "id": 1,
        "name": "John Doe",
        "city": "New York",
        "department": "Engineering"
    },
    {
        "id": 2,
        "name": "Jane Smith",
        "city": "Los Angeles",
        "department": "Marketing"
    },
    {
        "id": 3,
        "name": "Michael Johnson",
        "city": "Chicago",
        "department": "Finance"
    }
]

@app.get("/")
def home():
    return {
        "message": "Welcome to Emp Management Api",
        "application": "Emp Management Api",
        "version": "1.0.0"
    }

@app.get("/employees")
def get_employees():
    return jsonify(employees)

if __name__ == "__main__":
    app.run(debug=True)
