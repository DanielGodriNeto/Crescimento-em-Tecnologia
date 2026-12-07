---
tags: [aws, cheatsheet, revisao-vespera]
---

# Cheatsheet de 1 Página — AWS Cloud Practitioner (Módulos 1 & 2)

Parte de: [[00-MAPA-AWS-Cloud-Practitioner]]

## Módulo 1 — Fundamentos da Nuvem
- **Cloud Computing:** *on-demand delivery* + *over the internet* + *pay-as-you-go*.
- **Deploy Models:** **Cloud** (100% nuvem) | **On-premises** (legado/local) | **Hybrid** (local + nuvem, inclui multi-cloud).
- **6 Benefícios:** (1) Fixo → variável, (2) Economias de escala, (3) Parar de adivinhar capacidade, (4) Velocidade/agilidade, (5) Parar de manter data centers, (6) Ir global em minutos.
- **Infra Global:** **Region** (>= 3 AZs isoladas) → **AZ** (>= 1 data center discreto). **HA** = downtime mínimo; **FT** = tolera múltiplas falhas.
- **Shared Responsibility:** **AWS = OF the Cloud** (físico, hardware, rede física, hypervisor) | **Cliente = IN the Cloud** (OS patches, apps, dados, IAM, criptografia client-side).

## Módulo 2 — Compute in the Cloud
- **EC2 Multi-tenancy:** VMs compartilham host físico, mas **isoladas pelo hypervisor**.
- **5 Famílias EC2:** **General** (equilíbrio) | **Compute** (CPU) | **Memory** (RAM / in-memory) | **Accelerated** (GPU/ML) | **Storage** (disco local alto throughput/IOPS).
- **Acesso AWS (tudo é API):** **Console** (visual) | **CLI** (scripts/automação) | **SDK / boto3** (código).
- **5 Preços EC2:** **On-Demand** (sem compromisso) | **Savings Plans** (gasto $/h flexível, críticos) | **Reserved** (até 75%, 1–3 anos previsíveis) | **Spot** (até 90%, tolera interrupção) | **Dedicated Hosts** (servidor físico exclusivo).
- **Scaling & Tráfego:** **AMI** = imagem consistente | **Auto Scaling** = ajusta nº de instâncias (*Dynamic* / *Predictive*) | **ELB** = distribui tráfego + health checks.
- **Mensageria (Loosely Coupled):** **SQS** = fila assíncrona (pull/desacoplamento) | **SNS** = Pub/Sub tempo real para vários assinantes (push).

## Módulo 3 — Exploring Compute Services
- **Serverless:** cliente gerencia **apenas o código**; AWS gerencia servidores, OS, escala e HA.
- **AWS Lambda:** *event-driven* (ex.: upload no S3 → processa imagem automaticamente). Não usar para BD relacional ou HPC de horas.
- **Containers (consistência dev→staging→prod):** **ECR** (armazena imagens) | **ECS** (orquestrador AWS) | **EKS** (Kubernetes) | **Fargate** (compute serverless para containers sem gerenciar EC2).
- **Compute Adicional:** **Elastic Beanstalk** (PaaS — sobe código, AWS cria EC2/ELB/ASG) | **AWS Batch** (milhares de jobs paralelos, ex.: *protein folding*) | **Amazon Lightsail** (blog/site pequeno com preço mensal previsível).

## Módulo 4 — Going Global
- **4 Fatores de Escolha de Region:** **Compliance** | **Proximidade (Latência)** | **Disponibilidade de Serviços** | **Preço**.
- **Edge Locations:** ficam **fora das Regions** e fazem **cache** de conteúdo perto do usuário (CloudFront).
- **AWS CloudFormation (IaC):** provisiona infraestrutura via código (YAML/JSON) com automação, consistência e repetibilidade multi-Region.

## Módulo 5 — Networking
- **VPC & Subnets:** rede virtual isolada; **Public Subnet** (rota para **Internet Gateway**) vs. **Private Subnet** (sem acesso direto da internet).
- **Conectividade:** **Site-to-Site VPN** (túnel via internet) | **AWS Client VPN** (trabalhadores remotos + auth avançada) | **AWS Direct Connect** (link físico dedicado, mais banda e consistência).
- **Firewall VPC (cliente gerencia):** **Security Group** (nível instância, **stateful**, só *Allow*) | **Network ACL** (nível subnet, **stateless**, *Allow + Deny*).
- **Global Networking:** **Route 53** (DNS + registro de domínios AWS e fora) | **CloudFront** (CDN cache vídeos/estático) | **Global Accelerator** (IPs estáticos + failover por saúde do endpoint na rede global AWS).

## Módulo 6 — Storage
- **Block Storage:** **Amazon EBS** (persistente para EC2, redimensionável, **EBS Snapshots** point-in-time) | **EC2 Instance Store** (temporário no host físico, **máximo I/O**, perde ao parar/terminar).
- **Object Storage:** **Amazon S3** (ilimitado, URLs/buckets) | **Storage Classes** (custo/GB + retrieval + duração mínima) | **S3 Lifecycle** (transição automática para Glacier).
- **File Storage:** **Amazon EFS** (Linux NFS/POSIX elástico compartilhado por múltiplas EC2) | **Amazon FSx** (Windows File Server SMB/AD/deduplicação, Lustre, OpenZFS, NetApp ONTAP).
- **Hybrid & DR:** **AWS Storage Gateway – File Gateway** (interface local de arquivos para S3 com cache) | **AWS Elastic Disaster Recovery** (replicação contínua e recuperação point-in-time rápida).

## Módulos 7 a 13 — Databases, AI/ML, Security, Monitoring, Pricing, Migration & Well-Architected
- **Databases (M7):** **RDS/Aurora** (SQL relacional) | **DynamoDB** (NoSQL serverless ms) | **Redshift** (Data Warehouse/BI) | **ElastiCache** (Redis/Memcached) | **AWS DMS** (migração mínimo downtime).
- **AI/ML & Analytics (M8):** **Bedrock** (GenAI Foundation Models via API) | **SageMaker** (treinar/hospedar ML) | **Athena** (SQL serverless no S3) | **Glue** (ETL serverless) | **QuickSight** (BI) | **Kinesis** (streaming).
- **Security (M9):** **IAM** (Least Privilege + MFA + Roles, nunca root) | **Organizations/SCPs** | **KMS** (chaves) | **Shield** (DDoS) | **WAF** (SQLi/XSS) | **GuardDuty** (ameaças) | **Inspector** (vulnerabilidades) | **Artifact** (relatórios compliance).
- **Monitoring (M10):** **CloudWatch** (métricas/alarmes) | **CloudTrail** (auditoria API: quem fez o quê) | **AWS Config** (histórico/compliance) | **Trusted Advisor** (boas práticas).
- **Pricing & Support (M11):** **Pricing Calculator** (estimar antes) | **Cost Explorer** (analisar) | **AWS Budgets** (alertas) | **Support:** Basic → Developer → Business (24/7 + full Trusted Advisor) → Enterprise (TAM + <15 min).
- **Migration (M12):** **AWS CAF** (6 perspectivas: Business/People/Governance + Platform/Security/Operations) | **6 Rs** (Rehost/Lift&Shift, Replatform, Refactor, Repurchase, Retire, Retain) | **Snow Family** (Snowcone/Snowball/Snowmobile).
- **Well-Architected (M13 — 6 Pilares):** Operational Excellence, Security, Reliability, Performance Efficiency, Cost Optimization, Sustainability.
