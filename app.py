from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/bfhl', methods=['POST'])
def process_data():
    try:
        
        request_data = request.get_json()
        if not request_data or 'data' not in request_data or not isinstance(request_data['data'], list):
            raise ValueError("Invalid input: JSON payload with a 'data' list is required.")

        input_array = request_data['data']
        
        # --- User Details ---
        user_id = "vivek_gautam_02022004"
        email = "vivek.gautam2022@vitstudent.ac.in"
        roll_number = "22BLC1158"
        # --------------------

        odd_numbers = []
        even_numbers = []
        alphabets = []
        special_characters = []
        all_alpha_chars = []
        total_sum = 0
        
        for item in input_array:
            item_str = str(item)
            
            
            if item_str.isalpha():
                alphabets.append(item_str.upper())
                for char in item_str:
                    all_alpha_chars.append(char)
          
            elif item_str.lstrip('-').isdigit():
                num = int(item_str)
                total_sum += num
                if num % 2 == 0:
                    even_numbers.append(str(num))
                else:
                    odd_numbers.append(str(num))
         
            else:
                special_characters.append(item_str)

     
        reversed_chars = all_alpha_chars[::-1]
        alternating_caps_list = []
        for i, char in enumerate(reversed_chars):
            if i % 2 == 0:
                alternating_caps_list.append(char.upper())
            else:
                alternating_caps_list.append(char.lower())
        
        concat_string = "".join(alternating_caps_list)

     
        response = {
            "is_success": True,
            "user_id": user_id,
            "email": email,
            "roll_number": roll_number,
            "odd_numbers": odd_numbers,
            "even_numbers": even_numbers,
            "alphabets": alphabets,
            "special_characters": special_characters,
            "sum": str(total_sum),
            "concat_string": concat_string
        }

        return jsonify(response), 200

    except Exception as e:
      
        return jsonify({
            "is_success": False, 
            "user_id": "shubham_singh_29082025",
            "error": str(e)
        }), 400

if __name__ == '__main__':
  
    app.run(host='0.0.0.0', port=5000)
