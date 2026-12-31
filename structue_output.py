
import json

# Step 1: Define the required schema
required_schema = {
    "name": str,
    "marks": int,
    "grade": str,
    "result": str
}

# Step 2: Simulate the AI model response
def model_response(attempt):

    if attempt == 1:
        # Incorrect output for testing validation
        return '{"name": "Rahul", "marks": "85", "grade": "A", "result": "Pass"}'

    else:
        # Correct JSON output
        return '{"name": "Rahul", "marks": 85, "grade": "A", "result": "Pass"}'


# Step 3: Validate the model output
def validate_output(data):

    if not isinstance(data, dict):
        return False

    # Check required keys and data types
    for key, data_type in required_schema.items():

        if key not in data:
            return False

        if type(data[key]) != data_type:
            return False

    # Check marks range
    if data["marks"] < 0 or data["marks"] > 100:
        return False

    return True


# Step 4: Retry if output is invalid
def get_valid_output():

    for attempt in range(1, 4):

        print("Attempt:", attempt)

        response = model_response(attempt)

        try:
            data = json.loads(response)

            if validate_output(data):
                print("Valid output received!")
                return data

            else:
                print("Invalid output. Retrying...")

        except json.JSONDecodeError:
            print("JSON error. Retrying...")

    print("Failed after 3 attempts.")
    return None


# Step 5: Display final result
result = get_valid_output()

if result is not None:

    print("\nFinal Student Details:")
    print(json.dumps(result, indent=4))
