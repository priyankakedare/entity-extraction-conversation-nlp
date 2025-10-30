from extractor import extract_entities
import json

def run_test(name, text):
    result = extract_entities(text)
    print("============================================================TEST:", name)
    print("- input -")
    print(text)
    print("- output -")
    print(json.dumps(result, indent=2))
    print()

# Test 1
run_test("basic tech user", """My name is Rohan. I work at Infosys as a backend engineer. I prefer Python over Java and I'm based in Bangalore.""")


# Test 2
run_test("food and music prefs", """I met Ayesha. She loves sushi but I prefer pizza. I live in Delhi.""")


