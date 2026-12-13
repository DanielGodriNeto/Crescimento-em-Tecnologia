# Projeto 05 — Lab de Infraestrutura Linux, Kubernetes, IaC, Redes & Suporte

> **Objetivo:** Consolidar prova prática de Infra, DevSecOps (Terraform + FinOps + Trivy), Linux/K8s, Redes e Suporte N1/N2 (Windows/PowerShell/Entra ID) sem precisar de servidor caro.

## Base do Projeto
Repositório de infraestrutura reproduzível e Base de Conhecimento (KB) operacional: provisiona recursos Free Tier com **Terraform** (com tags FinOps e scan Trivy), orquestra a API do **Projeto 01** em Kubernetes local, aplica hardening Linux/Cloudflare, configura automação Ansible, simula redes/VPN com captura de pacotes e documenta runbooks reais de suporte e DR.

## Cursos E1 que Alimentam este Projeto
- **Provas & Certificados:** Microsoft Applied Skills (Azure Admin/AD + AKS + Entra ID + SQL Server) · Linux Foundation `LFS101` (Linux) + `LFS158` (Kubernetes) + `LFEL1002` (Rust) · Isovalent/CNCF eBPF Labs · Cisco NetAcad (Networking + Cyber) · Simplilearn SkillUp (Terraform + Ansible) · Snyk Learn · IBM SkillsBuild (Agile + Cyber)

## Tecnologias & Stack
- **IaC, Automação & FinOps (Mercado 2026):** **Terraform** (módulo S3 + IAM role + OIDC com tags **FinOps** `env`/`owner`/`cost-center` e script de teardown) + playbook **Ansible** (Docker + Nginx) + **Trivy config** (scan de IaC no CI) + **Snyk/SonarCloud**
- **Orquestração & Edge:** Kubernetes local (`kind` ou `k3s`) com `Deployment`, `Service`, `ConfigMap`, `Secret`, `Ingress` + **Cloudflare Tunnel/WAF** gratuito protegendo endpoint de teste
- **Linux, Empacotamento & Segurança:** `systemd` (unit files), hardening (`sshd_config`, `fail2ban`, `UFW`), scripts Bash robustos (`set -euo pipefail` + `shellcheck`), pacote `.deb` ou `PKGBUILD` (Arch) para um utilitário próprio
- **Redes & Backup/DR:** WireGuard VPN, captura Wireshark (DNS/HTTP/TCP), `pg_dump` automatizado + teste de restore no CI com RTO/RPO medidos
- **Suporte Corporativo & Compliance:** Playbooks Jira/ITIL (SLA, triagem), diagnóstico Windows 11/PowerShell (`Event Viewer`), lab **Microsoft Entra ID** (usuários, MFA, SSO/OIDC) e checklist técnico **OWASP Top 10 / LGPD / SOC 2**

## Metodologia & Entregáveis
1. **Shift-Left & Reprodutibilidade:** toda infraestrutura passa por `shellcheck` + `trivy config` + `terraform validate` no GitHub Actions.
2. **Runbooks acionáveis (`runbooks/`):** passo a passo curto de diagnóstico, causa raiz e resolução (formato usado em times de SRE e Suporte N2).
3. **Evidências:** capturas de `kubectl get pods`, saída `shellcheck`/`trivy`, relatório de restore e diagrama de rede/VPC em Mermaid.

## Gaps Resolvidos (10 P1 + 8 P2/2026)
- **P1:** `#15` Kubernetes básico, `#16` Active Directory & Microsoft Entra ID, `#21` Helpdesk / Ticketing & SLA (ITIL), `#27` Azure Fundamentos, `#30` Troubleshooting Windows 11 & PowerShell, `#32` Redes Práticas (DNS/VPN/Wireshark), `#45` OWASP Top 10, `#48` `systemd` & Serviços Linux, `#71` Backup, DR & Restore testado, `#73` Hardening Linux, `#74` Shell Scripting robusto
- **P2 & Mercado 2026:** `#50` Terraform / IaC, `#76` Compliance (SOC 2/LGPD), `#84` SonarCloud/Snyk, `#85` IAM/SSO, `#86` Ansible, `#87` Redes em Nuvem (VPC/SG), `#97` Empacotamento Linux (`.deb`/`PKGBUILD`), `#102` Cloudflare Tunnel/WAF, **FinOps tagging + Trivy IaC scan**

## Evolução v2 — Nível Pleno (Upgrade no Mesmo Repo — Foco Cibersegurança & CloudSec)
> *Fazer somente após fechar a v1 acima — transforma o lab em portfólio sólido de DevSecOps / Blue Team / Cloud Security.*
- **Zero Trust no Kubernetes:** aplicar `NetworkPolicies` isolando namespaces/pods, rodar container com usuário não-root / filesystem read-only e validar **assinatura de imagens (`cosign`)** + política de cluster.
- **Detecção de Ameaças & SIEM Local (Blue Team):** subir stack de monitoramento/alertas de segurança (ex.: regras de detecção sobre logs estruturados Linux/API ou **Wazuh** local) com simulação documentada de ataque e alerta gerado.
- **Pentest / Validação Ofensiva Ética (Red Team):** documentar testes controlados contra sua própria API em ambiente isolado (enumeração, brute-force bloqueado pelo `fail2ban`/rate limit, SQLi/XSS bloqueados) + correção comprovada.
- **SRE & FinOps Pleno:** escrever 1 **Postmortem Blameless** de incidente simulado (ex.: falha de disco/banco + restore RTO medido) e configurar política de **S3 Lifecycle + alertas de custo**.

---

## Instruções de Feedback & Retorno (Salvar neste folder)
Ao avançar ou concluir este projeto, registre suas anotações **aqui mesmo** (e salve evidências/capturas em `Crescimento-em-Tecnologia/anotacoes/projeto-05/`).

- **Status:** `[ ] Não iniciado` | `[ ] Em andamento` | `[ ] Concluído`
- **Link do repositório:** 
- **Métricas reais para o CV:** (ex.: tempo de restore RTO medido, 0 alertas `shellcheck`/`trivy`, nº de runbooks publicados)
- **Principais aprendizados / dificuldades:**
  - 
- **Cenários de falha/troubleshooting testados:**
  - 
- **Próximo passo ao retomar:**
  - 
