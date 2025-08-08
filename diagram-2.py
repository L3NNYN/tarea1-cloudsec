from diagrams import Diagram, Cluster
from diagrams.k8s.compute import Pod
from diagrams.k8s.network import Ingress
from diagrams.aws.security import KMS, SecretsManager, IAM
from diagrams.aws.network import ELB, Route53, CloudFront
from diagrams.aws.security import WAF
from diagrams.aws.database import RDS
from diagrams.onprem.compute import Server
from diagrams.onprem.network import Internet

with Diagram("OmniOne OpenDID - Arquitectura Recomendada", show=False, direction="LR"):

    # Infraestructura externa
    internet = Internet("Internet")
    dns = Route53("Route 53")
    cloudfront = CloudFront("CloudFront CDN")
    waf = WAF("WAF")
    api_gateway = ELB("API Gateway")

    with Cluster("Kubernetes Cluster"):

        ingress = Ingress("Ingress Controller")

        with Cluster("wallet-services-ns"):
            wallet = Pod("Wallet Service")
            capp = Pod("CApp Service")
            user = Pod("User Service")

        with Cluster("issuer-services-ns"):
            issuer = Pod("Issuer Service")

        with Cluster("verifier-services-ns"):
            verifier = Pod("Verifier Service")

        with Cluster("trusted-ns"):
            trust_agent = Pod("Trust Agent")
            trusted_notif = Pod("Trusted Notification Service")

        with Cluster("external-services-ns"):
            notif = Pod("Notification Service")

        legacy = Pod("Legacy API Middleware")

        # Conexiones internas (Service Mesh - mTLS + AuthZ)
        wallet >> issuer
        wallet >> verifier
        issuer >> notif >> trust_agent
        [issuer, verifier] >> legacy

        # Entrada de tráfico desde el Ingress
        ingress >> [wallet, capp, user]

    with Cluster("Data Protection"):
        secrets = SecretsManager("Secrets Manager")
        kms = KMS("AWS KMS")
        issuer >> secrets >> kms
        iam = IAM("IAM Role for SA")
        issuer >> iam

    with Cluster("Database Layer"):
        db = RDS("Amazon RDS (PostgreSQL)")
        ledger = Server("HyperLedger Fabric")

        # Acceso a base de datos
        wallet >> db
        capp >> db
        user >> db
        issuer >> db
        trust_agent >> ledger

    mail = Server("Mail Service")
    internet >> dns >> cloudfront >> waf >> api_gateway >> ingress
    issuer >> mail
