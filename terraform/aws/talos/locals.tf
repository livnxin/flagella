locals {
  kube_prism_port           = 7445
  cluster_endpoint          = "https://${var.controlplane_ip}:6443"
  cluster_internal_endpoint = "https://${var.controlplane_private_ip}:6443"
  common_machine_configs = [
    {
      apiVersion = "v1alpha1"
      kind       = "KubeProxyConfig"
      enabled    = false
    },
    {
      apiVersion = "v1alpha1"
      kind       = "KubeFlannelCNIConfig"
      "$patch"   = "delete"
    },
  ]
}