# AI-Resume-Builder





input: personal data, Technical skills, Experience, projects
output: ATS optimized best resume

# Step 1
Personal data:
Name, email, mobile number, links (linkedin, project links)

Technical Skills:
Reactsjs, python, gen-ai, core java, mysql

Experience:
2 years

Project data:
i worked on car pooling company quickride. Developed website, worked on both ui and backend. little bit experienced in aws services like ec2, s3, cloudfront.

2nd project taxaition.com AI ITR filing website, worked on backend only

# Step 2
Check missing pieces, confirm and collect from user and proceed.

# Step 3
Generate content

# Step 4
Approval and rewrite

# Confirm and Generate docx, pdf


UI:
Text box: user chat -> ui bloxk ->api call -> receive data, llm
AI replies

Resume content -> UI Block -> API

Textbox -> rewrite -> api
Buttons -> approval -> api

generate files -> api -> tools
Download option




# Folder Structure


# clone project
# run:  pip install -r requirements.txt

# run server
uvicorn app:app --reload