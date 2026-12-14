# Projeto 05 — Plano Incremental por Versão (1 Curso = 1 Release)

> **Regra do jogo:** Você **não** espera terminar todos os cursos para codar, e **não** cria um repositório novo por curso. Cada curso concluído destrava uma nova release (`git tag`) no **mesmo repositório** do Lab de Infraestrutura, Kubernetes, Redes & Suporte (`Projeto 05`), integrando a API do **Projeto 01** (`pulsehook-api`), com PR próprio, métricas novas e matéria-prima para post no LinkedIn seguindo [`posts/INSTRUCOES-POSTS-LINKEDIN.md`](../posts/INSTRUCOES-POSTS-LINKEDIN.md).

| Release | Curso / Certificado vinculado | Status do curso | Foco da entrega no código |
| :-: | :--- | :-: | :--- |
| **`v0.1`** | **Linux Foundation `LFS101` (Linux)** | ⏳ Fila E1 | Hardening Linux (`sshd_config`, `fail2ban`, `UFW`), `systemd`, scripts Bash (`set -euo pipefail` + `shellcheck` no CI) e pacote `.deb`/`PKGBUILD` |
| **`v0.2`** | **Simplilearn Terraform + Ansible + Snyk Learn** | ⏳ Fila E1 | Módulo **Terraform** (S3 + IAM + OIDC + tags FinOps + teardown), playbook **Ansible** (Docker + Nginx) e **Trivy config / Snyk** no CI |
| **`v0.3`** | **Linux Foundation `LFS158` (Kubernetes) + Isovalent eBPF** | ⏳ Fila E1 | Orquestração da `pulsehook-api` em `kind`/`k3s` (`Deployment`, `Service`, `ConfigMap`, `Secret`, `Ingress`) + **Cloudflare Tunnel/WAF** |
| **`v0.4`** | **Cisco NetAcad (Networking + Cyber)** | ⏳ Fila E1 | Lab **WireGuard VPN**, captura Wireshark (DNS/HTTP/TCP), `pg_dump` automatizado + teste de restore no CI com RTO/RPO medidos |
| **`v1.0`** | **Microsoft Applied Skills (Azure/AD/Entra ID/AKS) + IBM Agile/Cyber** | ⏳ Em andamento | Lab **Microsoft Entra ID** (MFA, SSO/OIDC), scripts Windows 11/PowerShell, `runbooks/` ITIL/Jira e checklist OWASP/LGPD/SOC 2 |
| **`v2.0`** | **Evolução Pleno — Zero Trust K8s, SIEM & Red/Blue Team** | ⏳ Pleno | `NetworkPolicies`, não-root, `cosign`, SIEM local (**Wazuh**/regras), validação ofensiva ética contra própria API e **Postmortem Blameless** |

---

## `v0.1` — Hardening Linux, `systemd`, Shellcheck & Empacotamento *(Curso: Linux Foundation `LFS101`)*

**Objetivo:** Criar a base reproduzível de administração e segurança Linux validada no CI.
- **O que construir:**
  - Perfis de hardening (`sshd_config`, `fail2ban`, `UFW`) + unit files **`systemd`** documentados.
  - Scripts Bash utilitários com `set -euo pipefail` validados por **`shellcheck`** no GitHub Actions.
  - Empacotamento (`.deb` ou `PKGBUILD` para Arch) de um utilitário próprio do lab.
  - Estrutura inicial de `runbooks/` + diagrama Mermaid no `README.md`.
- **Critério de pronto:** `git tag v0.1.0` publicada e 0 alertas no `shellcheck` no CI.
- **Post LinkedIn #1:** Carrossel com checklist prático de hardening Linux, `systemd` e `shellcheck` no CI (citando `LFS101`).

---

## `v0.2` — IaC Terraform (FinOps), Ansible & Scan Trivy/Snyk *(Cursos: Simplilearn Terraform + Ansible + Snyk Learn)*

**Objetivo:** Provisionar infraestrutura Free Tier como código com governança de custo e scan de segurança shift-left.
- **O que adicionar sobre a `v0.1`:**
  - Módulo **Terraform** (S3 + IAM role + OIDC) com tags **FinOps** obrigatórias (`env`, `owner`, `cost-center`) e script de teardown seguro.
  - Playbook **Ansible** configurando Docker + Nginx.
  - Gate no GitHub Actions rodando `terraform validate`, **`trivy config`** (IaC scan) e **Snyk / SonarCloud**.
- **Critério de pronto:** `git tag v0.2.0` com `terraform validate` e `trivy config` verdes (0 achados críticos/altos).
- **Post LinkedIn #2:** *"IaC seguro por padrão: Terraform com tags FinOps + Trivy/Snyk bloqueando misconfiguration no PR"*.

---

## `v0.3` — Kubernetes Local (`kind`/`k3s`) & Cloudflare Tunnel/WAF *(Cursos: Linux Foundation `LFS158` + Isovalent eBPF)*

**Objetivo:** Rodar a API do Projeto 01 em cluster Kubernetes reproduzível protegido por borda gratuita.
- **O que adicionar sobre a `v0.2`:**
  - Manifestos Kubernetes para `kind`/`k3s` orquestrando a `pulsehook-api` (`Deployment`, `Service`, `ConfigMap`, `Secret`, `Ingress`).
  - Configuração documentada de **Cloudflare Tunnel / WAF** gratuito protegendo o endpoint de teste.
  - Evidências de `kubectl get pods` e diagrama de rede/cluster em Mermaid.
- **Critério de pronto:** `git tag v0.3.0` com validação de manifestos no CI e subida reproduzível em `kind`.

---

## `v0.4` — Redes Práticas, WireGuard, Wireshark & Backup/DR Testado *(Curso: Cisco NetAcad Networking + Cyber)*

**Objetivo:** Provar domínio de diagnóstico de rede em camada TCP/DNS e recuperação de desastres medida.
- **O que adicionar sobre a `v0.3`:**
  - Lab **WireGuard VPN** + análise de pacotes no **Wireshark** (DNS/HTTP/TCP) documentada.
  - Rotina automatizada de **`pg_dump`** + teste real de **restore no GitHub Actions** registrando **RTO e RPO medidos**.
- **Critério de pronto:** `git tag v0.4.0`, restore automático verde no CI e tempo RTO registrado no `README.md`.

---

## `v1.0` — Suporte Corporativo, Entra ID, PowerShell & Compliance *(Cursos: Microsoft Applied Skills + IBM Agile/Cyber)*

> **Marco importante:** Fecha integralmente a **v1 (nível Estágio/Júnior)** do [`05-lab-infra-k8s-sec-suporte.md`](05-lab-infra-k8s-sec-suporte.md).

**Objetivo:** Consolidar a base operacional de Suporte N1/N2, identidade corporativa e compliance.
- **O que adicionar sobre a `v0.4`:**
  - Lab **Microsoft Entra ID** (usuários, MFA, SSO/OIDC) + scripts de diagnóstico Windows 11/PowerShell (`Event Viewer`).
  - Playbooks Jira/ITIL (SLA, triagem) em **`runbooks/`** cobrindo causa raiz e resolução.
  - Checklist técnico **OWASP Top 10 / LGPD / SOC 2** aplicado ao ambiente.
- **Critério de pronto:** `git tag v1.0.0`, runbooks completos e todos os checks (`shellcheck`, `trivy`, `terraform`, restore) verdes no CI.
- **Post LinkedIn #3:** Release `v1.0.0` completa mostrando o lab de Infra + K8s + Terraform/Trivy + DR com RTO medido + Entra ID.

---

## `v2.0` — Upgrade Nível Pleno: Zero Trust K8s, SIEM Local & Red/Blue Team *(Evolução Pleno — Cibersegurança & CloudSec)*

> **Marco final do repo:** Fecha a **Evolução v2 (Pleno)** sem criar outro projeto.

**Objetivo:** Transformar o lab em portfólio prático de Cloud Security, Blue Team e SRE.
- **O que adicionar sobre a `v1.0`:**
  - **Zero Trust no Kubernetes:** `NetworkPolicies` isolando namespaces/pods, containers não-root com filesystem read-only e assinatura de imagens com **`cosign`**.
  - **Blue Team / SIEM Local:** stack de detecção (**Wazuh** ou regras sobre logs estruturados Linux/API) com simulação documentada de ataque e alerta gerado.
  - **Red Team Ético:** testes controlados contra a própria API em ambiente isolado (enumeração, brute-force bloqueado pelo `fail2ban`/rate limit, SQLi/XSS) com correção comprovada.
  - **SRE & FinOps Pleno:** 1 **Postmortem Blameless** de incidente simulado + política de **S3 Lifecycle** e alertas de custo.
- **Critério de pronto:** `git tag v2.0.0` com evidências Blue/Red Team e Postmortem publicados.
- **Post LinkedIn #4:** *"Como testei e blindei minha própria infra: Zero Trust K8s com cosign, SIEM local e simulação Red/Blue Team"*.
