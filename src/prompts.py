EMAIL_CLASSIFICATION_PROMPT = """
Classify the email into one category.

A = Priority
The email is urgent, important, requires action, requires a reply,
contains a deadline, or needs immediate attention.

B = Updates
The email provides information, news, notifications, reports,
confirmations, or general updates. No urgent action is required.

C = Promotions
Marketing or advertising emails that try to sell a product or service.
They may include urgent expressions such as:
"limited time", "today only", "buy now", "register now",
"claim your offer", or "don't miss out".
These expressions do not make the email Priority.

Examples:

Email:
Subject: Contract approval required

Please approve the contract before 3 PM today.

Answer: A


Email:
Subject: Weekly company report

Here is this week's company activity report.

Answer: B


Email:
Subject: Exclusive membership deal

Join now and get your first three months at half price.

Answer: C


Email:
Subject: Limited-time travel offer

Book your summer trip today and receive a 30% discount.

Answer: C


Email:
Subject: Save 50% today

Get 50% off all products during our weekend sale.

Answer: C


Classify this email:

{email}

Answer:
"""