import json
import os

POLICY_DIR = "data/policies"


def load_policies():
    all_policies = []

    for filename in os.listdir(POLICY_DIR):
        if filename.endswith(".json"):

            filepath = os.path.join(POLICY_DIR, filename)

            with open(filepath, "r") as file:
                data = json.load(file)
                all_policies.append(data)

    return all_policies


def retrieve_relevant_policies(topic: str):

    topic = topic.lower()

    policies = load_policies()

    matched = []

    for country_data in policies:

        matched_items = []

        for policy in country_data["policies"]:

            content = policy["content"].lower()
            title = policy["title"].lower()

            if topic in content or topic in title:

                matched_items.append(policy)

        if matched_items:

            matched.append({
                "country": country_data["country"],
                "policies": matched_items
            })

    return matched