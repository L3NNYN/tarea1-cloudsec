from diagrams import Diagram, Cluster
from diagrams.aws.network import Route53, CloudFront, ELB
from diagrams.aws.security import WAF
from diagrams.k8s.network import Ingress
from diagrams.k8s.compute import Pod
from diagrams.aws.database import RDS
from diagrams.onprem.compute import Server
from diagrams.onprem.compute import Server
from diagrams.onprem.network import Internet


with Diagram("OmniOne OpenDID - Arquitectura Base", show=False, direction="LR"):

    internet = Internet("Internet")
    dns = Route53("DNS Zones")
    cloudfront = CloudFront("Amazon CloudFront")
    waf = WAF("WAF")
    api_gateway = ELB("Amazon API Gateway")

    with Cluster("Kubernetes Cluster"):

        ingress = Ingress("Ingress")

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
            trusted_notification = Pod("Trusted Notification")

        with Cluster("external-services-ns"):
            notif = Pod("Notification Service")

        legacy_api = Pod("Legacy API Middleware")

        # Internals
        wallet >> issuer
        wallet >> verifier
        issuer >> notif
        verifier >> legacy_api
        issuer >> legacy_api
        notif >> trust_agent

    with Cluster("Database Layer"):
        db = RDS("Amazon RDS (PostgreSQL)")
        fabric = Server("HyperLedger Fabric")

    mail = Server("Mail Service")

    # External flow
    internet >> dns >> cloudfront >> waf >> api_gateway >> ingress
    ingress >> [wallet, capp, user]
    [wallet, capp, user, issuer] >> db
    trust_agent >> fabric
    issuer >> mail
