import 'dart:convert';
import 'package:http/http.dart' as http;

class ApiService {
final String baseUrl = "http://10.25.72.34:5000";



  Future<Map<String, dynamic>?> getCropPrediction(Map<String, dynamic> inputData) async {
    try {
      final response = await http.post(
        Uri.parse("$baseUrl/predict"),
        headers: {"Content-Type": "application/json"},
        body: jsonEncode(inputData),
      );

      if (response.statusCode == 200) {
        return jsonDecode(response.body);
      } else {
        print("Error: ${response.body}");
        return null;
      }
    } catch (e) {
      print("Exception: $e");
      return null;
    }
  }
}
