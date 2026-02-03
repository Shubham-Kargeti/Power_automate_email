from power_automate_trigger import trigger_email_flow


if __name__ == "__main__":
    status, response = trigger_email_flow(
        email="yashvin.goyal@nagarro.com",
        assessment_link="http://13.202.80.42:5174/candidate-assessment/assess_2daf0d41406e"
    )

    print("Status Code:", status)
    print("Response:", response)
