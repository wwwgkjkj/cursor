import json

try:
    with open('/workspace/test_case_response.json', 'r') as f:
        data = json.load(f)
    
    if data.get('code') == 0:
        content = data['data']['content']
        with open('/workspace/测试要求.md', 'w') as f:
            f.write(content)
        print("Successfully extracted content.")
    else:
        print(f"Error in response: {data}")
except Exception as e:
    print(f"Exception: {e}")
