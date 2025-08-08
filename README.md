# Arquitectura OmniOne OpenDID – Seguridad en la Nube

Este repositorio contiene los diagramas y archivos asociados a la arquitectura de despliegue de la solución OmniOne OpenDID, con un enfoque en seguridad en la nube sobre infraestructura AWS.

El propósito es representar de forma clara los componentes de la arquitectura original, y proponer una mejora concreta en términos de protección de datos, autenticación interna entre servicios y gestión de secretos.

---

## Arquitectura Base

La arquitectura base implementa mecanismos de protección perimetral a través de:

- Gestión de dominios y resolución DNS con Route 53.
- Distribución de contenido y protección ante ataques con CloudFront y AWS WAF.
- Exposición controlada de endpoints a través de API Gateway e Ingress Controller.

Dentro del clúster Kubernetes se organizan distintos microservicios distribuidos en namespaces, incluyendo el Wallet Service, CApp, User Service, Verifier, Issuer y Trust Agent. La comunicación entre estos servicios aún no contempla cifrado interno o control estricto de privilegios.

Este diseño inicial proporciona una buena base de seguridad externa, pero expone oportunidades de mejora en la comunicación interna y en la gestión de material sensible (claves, tokens, certificados).

![Arquitectura Base - OmniOne OpenDID](diagramas\omnione_opendid_-_arquitectura_base.png)

---

## Recomendación de Mejora en Seguridad

**[Recomendación Técnica – Enfoque: Protección de Datos e Identidades Internas]**

Se propone incorporar tres elementos clave que fortalecen significativamente la seguridad de la arquitectura, especialmente considerando que se trata de una solución de identidad digital descentralizada:

1. **Service Mesh con mTLS y control de autorización (AuthZ):**  
   Permite establecer canales de comunicación cifrados entre los microservicios internos, autenticación mutua entre pods, y políticas de acceso basadas en identidad. Esta capa ayuda a prevenir movimientos laterales dentro del clúster y asegura que los servicios solo se comuniquen con quienes están autorizados.

2. **Gestión de secretos con AWS Secrets Manager:**  
   Evita la exposición de credenciales sensibles dentro de variables de entorno o archivos. Proporciona almacenamiento seguro, rotación automática de secretos y auditoría de accesos.

3. **Uso de AWS KMS para cifrado de llaves y datos críticos:**  
   El servicio Issuer, encargado de generar credenciales verificables, necesita proteger claves privadas. Integrar KMS permite un control centralizado de llaves y cumplimiento de políticas de cifrado en tránsito y en reposo.

Adicionalmente, se incorpora el uso de **IAM Roles for Service Accounts (IRSA)** para evitar el uso de credenciales estáticas por parte de los pods que deben interactuar con servicios de AWS.

Estos cambios aplican el principio de mínimo privilegio y aseguran un entorno de confianza cero (Zero Trust), que es especialmente relevante en soluciones que gestionan identidad descentralizada.

---

## Arquitectura Recomendada

![Arquitectura Recomendada - OmniOne OpenDID](diagramas\omnione_opendid_-_arquitectura_recomendada.png)

La estructura base se mantiene, pero se incorpora el Service Mesh, Secrets Manager, KMS y la relación específica del Issuer con estos servicios de seguridad.

Este diseño prioriza la confidencialidad, integridad y control de acceso interno en entornos cloud nativos.

Esta propuesta busca reforzar la seguridad sin comprometer la simplicidad del diseño ni la escalabilidad del sistema. Las tecnologías seleccionadas se alinean con buenas prácticas en arquitecturas modernas en la nube y permiten mantener la confidencialidad de las credenciales y datos que circulan en la solución.

---
