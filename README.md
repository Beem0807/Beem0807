<h1 align="center">Mohamed Nabeem</h1>
<p align="center"><b>Staff SRE · Kubernetes · AWS · AI Infrastructure</b></p>
<p align="center"><i>I build cloud-native systems that don't break — from bare metal to the cloud.</i></p>

<p align="center">
  <a href="https://nabeem.com">nabeem.com</a> ·
  <a href="https://www.linkedin.com/in/nabeem/">LinkedIn</a> ·
  <a href="https://medium.com/@mr-beem">Medium</a> ·
  <a href="mailto:pnabeem99@gmail.com">Email</a>
</p>

<p align="center">
  <img src="assets/terminal.svg" width="860" alt="nabeem@infra:~$ whoami - Staff Site Reliability Engineer, 6+ years keeping production up, from bare-metal datacenters to Kubernetes, AWS and GPU inference. cat fun-fact.txt - Athlete and fitness enthusiast at heart; computer science engineer by profession."/>
</p>

## <img src="assets/cmd-projects.svg" height="38" alt="cd projects/"/>

| Project | What it is |
|---|---|
| **[LLM Inference Platform](https://github.com/Beem0807/llm-inference-platform)** · [case study ↗](https://nabeem.com/projects/llm-inference-platform) | **Disaggregated LLM serving** on the EKS platform — **NVIDIA Dynamo** and **SGLang** with prefill and decode on separate Karpenter GPU pools, each TP=2 across nodes with gang scheduling, the KV cache tiered from GPU to host RAM to a shared **Mooncake** store with KV-aware routing, and weights streamed from S3. |
| **[MLOps Platform](https://github.com/Beem0807/mlops-platform)** · [case study ↗](https://nabeem.com/projects/mlops-platform) | An end-to-end **MLOps platform** built on top of the EKS platform — **DVC**-versioned datasets, **Kubeflow** training pipelines, an **MLflow** registry, **KServe** serving behind TLS, and **Evidently** drift detection wired into Prometheus alerts and Grafana dashboards. |
| **[EKS GitOps Platform](https://github.com/Beem0807/eks-gitops-platform)** · [case study ↗](https://nabeem.com/projects/eks-gitops-platform) | A production-style Amazon **EKS** platform — Terraform + ArgoCD App-of-Apps + Karpenter + full observability, backup, and Kyverno policy across ~30 components, all reconciled from one repo. |
| **[Reach](https://github.com/Beem0807/reach)** · [case study ↗](https://nabeem.com/projects/reach) | Give AI agents **policy-controlled** access to every machine you own — without SSH, VPNs, or open ports. Go, MCP, zero-trust, approval workflows. |
| **[Namespace Bootstrap Operator](https://github.com/Beem0807/namespace-bootstrap-operator)** · [case study ↗](https://nabeem.com/projects/namespace-bootstrap-operator) | A Kubernetes **operator** that turns one `NamespaceProfile` resource into a governed namespace — **ResourceQuota, LimitRange, NetworkPolicies and Pod Security** labels — then keeps it that way, correcting drift on a watch event or refusing it outright at admission. Go, Kubebuilder, CEL, server-side apply. |
| **[Bare Metal K8s](https://github.com/Beem0807/bare-metal-k8s)** · [case study ↗](https://nabeem.com/projects/bare-metal-k8s) | Netboot blank machines into a **k3s** cluster in one command — under **UEFI Secure Boot with keys I mint myself**. My own PK/KEK/db sign the whole `shim → GRUB → kernel` chain: DHCP → UEFI HTTP Boot → autoinstall → Ansible → k3s. |

## <img src="assets/cmd-skills.svg" height="38" alt="ls skills/"/>

The tooling I reach for to build, secure, and operate systems at scale.

**Cloud** &nbsp;
![AWS](https://img.shields.io/badge/AWS-232F3E?logo=amazonwebservices&logoColor=white)
![Azure](https://img.shields.io/badge/Azure-0078D4?logo=microsoftazure&logoColor=white)
![GCP](https://img.shields.io/badge/GCP-4285F4?logo=googlecloud&logoColor=white)

**Containers &amp; Orchestration** &nbsp;
![Kubernetes](https://img.shields.io/badge/Kubernetes-326CE5?logo=kubernetes&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?logo=docker&logoColor=white)
![Helm](https://img.shields.io/badge/Helm-0F1689?logo=helm&logoColor=white)
![Istio](https://img.shields.io/badge/Istio-466BB0?logo=istio&logoColor=white)
![Karpenter](https://img.shields.io/badge/Karpenter-232F3E)
![Calico](https://img.shields.io/badge/Calico-F26A2E)

**IaC &amp; CI/CD** &nbsp;
![Terraform](https://img.shields.io/badge/Terraform-7B42BC?logo=terraform&logoColor=white)
![Ansible](https://img.shields.io/badge/Ansible-EE0000?logo=ansible&logoColor=white)
![Argo CD](https://img.shields.io/badge/Argo%20CD-EF7B4D?logo=argo&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub%20Actions-2088FF?logo=githubactions&logoColor=white)
![Jenkins](https://img.shields.io/badge/Jenkins-D24939?logo=jenkins&logoColor=white)
![Crossplane](https://img.shields.io/badge/Crossplane-2E7D32)

**Observability** &nbsp;
![Prometheus](https://img.shields.io/badge/Prometheus-E6522C?logo=prometheus&logoColor=white)
![Grafana](https://img.shields.io/badge/Grafana-F46800?logo=grafana&logoColor=white)
![Loki](https://img.shields.io/badge/Loki-F46800?logo=grafana&logoColor=white)
![Tempo](https://img.shields.io/badge/Tempo-F46800?logo=grafana&logoColor=white)
![OpenTelemetry](https://img.shields.io/badge/OpenTelemetry-425CC7?logo=opentelemetry&logoColor=white)
![Thanos](https://img.shields.io/badge/Thanos-6D43A6)

**MLOps &amp; ML Platform** &nbsp;
![Kubeflow Pipelines](https://img.shields.io/badge/Kubeflow%20Pipelines-014BD1)
![MLflow](https://img.shields.io/badge/MLflow-0194E2?logo=mlflow&logoColor=white)
![KServe](https://img.shields.io/badge/KServe-326CE5)
![DVC](https://img.shields.io/badge/DVC-13ADC7?logo=dvc&logoColor=white)
![Evidently](https://img.shields.io/badge/Evidently-D4482A)

**AI Infrastructure &amp; GPU** &nbsp;
![vLLM](https://img.shields.io/badge/vLLM-5A86E0?logo=vllm&logoColor=white)
![SGLang](https://img.shields.io/badge/SGLang-A83000)
![llm-d](https://img.shields.io/badge/llm--d-783078)
![LMCache](https://img.shields.io/badge/LMCache-F07830)
![Mooncake](https://img.shields.io/badge/Mooncake-111111)
![NVIDIA Dynamo](https://img.shields.io/badge/NVIDIA%20Dynamo-76B900?logo=nvidia&logoColor=white)
![MIG](https://img.shields.io/badge/MIG-76B900?logo=nvidia&logoColor=white)
![NVIDIA GPU Operator](https://img.shields.io/badge/GPU%20Operator-76B900?logo=nvidia&logoColor=white)
![KAI Scheduler](https://img.shields.io/badge/KAI%20Scheduler-76B900?logo=nvidia&logoColor=white)
![Kueue](https://img.shields.io/badge/Kueue-326CE5)
![Volcano](https://img.shields.io/badge/Volcano-EB301A)

**Security** &nbsp;
![Trivy](https://img.shields.io/badge/Trivy-1904DA)
![Checkov](https://img.shields.io/badge/Checkov-6D28D9)
![Kyverno](https://img.shields.io/badge/Kyverno-1E73C3)
![Vault](https://img.shields.io/badge/Vault-000000?logo=vault&logoColor=white)

**Languages &amp; tooling** &nbsp;
![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Go](https://img.shields.io/badge/Go-00ADD8?logo=go&logoColor=white)
![Bash](https://img.shields.io/badge/Bash-4EAA25?logo=gnubash&logoColor=white)
![Linux](https://img.shields.io/badge/Linux-FCC624?logo=linux&logoColor=black)
![Nginx](https://img.shields.io/badge/Nginx-009639?logo=nginx&logoColor=white)

## <img src="assets/cmd-certs.svg" height="38" alt="ls -l certs/"/>

[![NVIDIA AI Infrastructure and Operations](https://img.shields.io/badge/NVIDIA-AI%20Infrastructure%20%26%20Operations%20Associate-76B900?logo=nvidia&logoColor=white)](https://credential.nvidia.com/0d279165-9817-4124-9337-fbe83cea419e)
[![AWS SA Pro](https://img.shields.io/badge/AWS-Solutions%20Architect%20Professional-FF9900?logo=amazonwebservices&logoColor=white)](https://www.credly.com/earner/earned/badge/af9b02fb-36cb-4122-ab11-dcbd42f08886)
[![AWS Dev Associate](https://img.shields.io/badge/AWS-Developer%20Associate-FF9900?logo=amazonwebservices&logoColor=white)](https://www.credly.com/earner/earned/badge/856226ba-ff1c-45e3-96e2-6a824e6ec602)
[![HashiCorp Terraform Associate](https://img.shields.io/badge/HashiCorp-Terraform%20Associate-7B42BC?logo=terraform&logoColor=white)](https://www.credly.com/earner/earned/badge/5de82399-6fa0-4ab3-8cef-eadd498bc550)
[![Azure Administrator Associate](https://img.shields.io/badge/Microsoft-Azure%20Administrator%20Associate-0078D4?logo=microsoftazure&logoColor=white)](https://learn.microsoft.com/api/credentials/share/en-us/MohamedNabeemP-9050/5E2B35CD312A3F08?sharingId=CD17655E17324355)

---

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Beem0807/Beem0807/output/snake-dark.svg"/>
  <img alt="Contribution graph being eaten by a snake" src="https://raw.githubusercontent.com/Beem0807/Beem0807/output/snake.svg"/>
</picture>

<p align="center"><code>nabeem@infra:~$ </code><i>from bare metal to the cloud.</i></p>
