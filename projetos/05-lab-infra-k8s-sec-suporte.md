# Projeto 05 — Lab de Infraestrutura Linux, Kubernetes, Redes & Runbooks de Suporte

> **Objetivo:** Consolidar prova prática de Infra, DevOps, Segurança e Suporte N1/N2 (Linux, K8s, Redes, Backup/DR, Windows/Entra ID) sem precisar de servidor caro.

## Base do Projeto
Repositório de infraestrutura reproduzível e Base de Conhecimento (KB) operacional: orquestra a API do **Projeto 01** em Kubernetes local, aplica hardening Linux, simula redes/VPN com captura de pacotes e documenta runbooks reais de suporte e recuperação de desastres.

## Tecnologias & Stack
- **Orquestração:** Kubernetes local (`kind` ou `k3s`) com manifestos `Deployment`, `Service`, `ConfigMap`, `Secret` e `Ingress`
- **Linux & Automação:** `systemd` (unit files), hardening (`sshd_config`, `fail2ban`, `UFW`), scripts Bash robustos (`set -euo pipefail`, validados com `shellcheck`)
- **Redes & Segurança:** WireGuard VPN, análise de tráfego com Wireshark (DNS/HTTP/TCP), checklist OWASP Top 10 aplicado à API
- **Backup & DR:** Script automatizado de `pg_dump` + teste documentado de restore em banco limpo com RTO/RPO medidos
- **Suporte Corporativo:** Playbooks estilo Jira/ITIL (SLA, triagem, escalonamento) + guia de diagnóstico Windows 11/PowerShell (`Event Viewer`, rede, serviços) + lab Microsoft Entra ID (usuários, grupos, MFA)

## Metodologia & Entregáveis
1. **Infrastructure as Code & Reprodutibilidade:** tudo versionado em Git com scripts idempotentes e checklist de verificação.
2. **Runbooks acionáveis (`runbooks/`):** passo a passo curto de diagnóstico, causa raiz e resolução (formato usado em times de SRE e Suporte N2).
3. **Evidências:** capturas de `kubectl get pods`, saída do `shellcheck`, relatório de teste de restore e diagrama de rede em Mermaid.

## Gaps P0/P1 Resolvidos (10)
- **P1:** `#005` Kubernetes básico, `#010` `systemd` & Serviços Linux, `#080` Active Directory & Microsoft Entra ID, `#081` Helpdesk / Ticketing & SLA (ITIL), `#082` Troubleshooting Windows 11 & PowerShell, `#083` Redes Práticas (DNS/VPN/Wireshark), `#084` OWASP Top 10, `#086` Backup, DR & Restore testado, `#087` Hardening Linux, `#098` Shell Scripting robusto

---

## Instruções de Feedback & Retorno (Salvar neste folder)
Ao avançar ou concluir este projeto, registre suas anotações **aqui mesmo** (e salve evidências/capturas em `Crescimento-em-Tecnologia/anotacoes/projeto-05/`).

- **Status:** `[ ] Não iniciado` | `[ ] Em andamento` | `[ ] Concluído`
- **Link do repositório:** 
- **Métricas reais para o CV:** (ex.: tempo de restore RTO medido, 0 alertas `shellcheck`, nº de runbooks publicados)
- **Principais aprendizados / dificuldades:**
  - 
- **Cenários de falha/troubleshooting testados:**
  - 
- **Próximo passo ao retomar:**
  - 
