from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas


def make_pdf(path="../data/devops_knowledge.pdf"):
    c = canvas.Canvas(path, pagesize=letter)
    text = c.beginText(40, 750)

    lines = [
        "DevOps Knowledge Base",
        "",
        "Q: What is DevOps?",
        "A: DevOps is a set of practices that combines software development and IT operations to shorten development lifecycle and improve deployment frequency.",
        "",
        "Q: What is CI/CD?",
        "A: CI/CD stands for Continuous Integration and Continuous Deployment. It automates code integration, testing, and deployment pipelines.",
        "",
        "Q: What is Docker?",
        "A: Docker is a containerization platform that allows developers to package applications and dependencies into containers.",
        "",
        "Q: What is Kubernetes?",
        "A: Kubernetes is an open-source container orchestration platform used to automate deployment, scaling, and management of containerized applications.",
        "",
        "Q: What is Infrastructure as Code?",
        "A: Infrastructure as Code (IaC) is the practice of managing infrastructure using code instead of manual configuration.",
        "",
        "Q: What is Terraform?",
        "A: Terraform is an Infrastructure as Code tool used to provision and manage cloud resources automatically.",
        "",
        "Q: What is a Docker Image?",
        "A: A Docker image is a lightweight, standalone package that contains everything needed to run an application.",
        "",
        "Q: What is a Kubernetes Pod?",
        "A: A Pod is the smallest deployable unit in Kubernetes that can contain one or more containers.",
    ]

    for line in lines:
        text.textLine(line)

    c.drawText(text)
    c.showPage()
    c.save()


if __name__ == "__main__":
    make_pdf()