import 'package:flutter/material.dart';
import 'services/api_service.dart';  // import the API service

void main() {
  runApp(const MyApp());
}

class MyApp extends StatelessWidget {
  const MyApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      debugShowCheckedModeBanner: false,
      title: 'Crop Recommendation',
      theme: ThemeData(primarySwatch: Colors.green),
      home: CropFormPage(),
    );
  }
}

class CropFormPage extends StatefulWidget {
  @override
  _CropFormPageState createState() => _CropFormPageState();
}

class _CropFormPageState extends State<CropFormPage> {
  final ApiService api = ApiService();
  final _formKey = GlobalKey<FormState>();

  // controllers for each field
  final Map<String, TextEditingController> _controllers = {
    "N": TextEditingController(),
    "P": TextEditingController(),
    "K": TextEditingController(),
    "temperature": TextEditingController(),
    "humidity": TextEditingController(),
    "ph": TextEditingController(),
    "rainfall": TextEditingController(),
  };

  String? _result;
  bool _loading = false;

  void _predictCrop() async {
    if (!_formKey.currentState!.validate()) return;

    setState(() {
      _loading = true;
      _result = null;
    });

    final inputData = {
      "N": double.parse(_controllers["N"]!.text),
      "P": double.parse(_controllers["P"]!.text),
      "K": double.parse(_controllers["K"]!.text),
      "temperature": double.parse(_controllers["temperature"]!.text),
      "humidity": double.parse(_controllers["humidity"]!.text),
      "ph": double.parse(_controllers["ph"]!.text),
      "rainfall": double.parse(_controllers["rainfall"]!.text),
    };

    final response = await api.getCropPrediction(inputData);

    setState(() {
      _loading = false;
      if (response != null && response.containsKey("recommendations")) {
        _result = response["recommendations"]
            .map((r) => "${r["crop"]} (${(r["score"] * 100).toStringAsFixed(1)}%)")
            .join("\n");
      } else {
        _result = "Error getting prediction.";
      }
    });
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: Text("Crop Recommendation")),
      body: Padding(
        padding: const EdgeInsets.all(16.0),
        child: Form(
          key: _formKey,
          child: ListView(
            children: [
              ..._controllers.keys.map((key) => TextFormField(
                    controller: _controllers[key],
                    decoration: InputDecoration(labelText: key),
                    keyboardType: TextInputType.number,
                    validator: (v) =>
                        v == null || v.isEmpty ? "Enter $key" : null,
                  )),
              const SizedBox(height: 20),
              ElevatedButton(
                onPressed: _predictCrop,
                child: const Text("Get Recommendation"),
              ),
              const SizedBox(height: 20),
              if (_loading) const Center(child: CircularProgressIndicator()),
              if (_result != null)
                Text(
                  _result!,
                  style: const TextStyle(
                      fontSize: 18, fontWeight: FontWeight.bold),
                ),
            ],
          ),
        ),
      ),
    );
  }
}
