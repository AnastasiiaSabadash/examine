terraform {
  required_version = ">= 1.0.0"

  required_providers {
    docker = {
      source  = "kreuzwerker/docker"
      version = "~> 3.0"
    }
  }
}

provider "docker" {}

variable "image_name" {
  type        = string
  default     = "sabdshh/exam:latest"
  description = "Docker image name and tag from Docker Hub"
}

variable "container_name" {
  type        = string
  default     = "progression-app-local"
  description = "Name of the local Docker container"
}

variable "app_port" {
  type        = number
  default     = 5000
  description = "Port used by the Flask application inside and outside the container"
}

resource "docker_image" "app" {
  name         = var.image_name
  keep_locally = true
}

resource "docker_container" "app" {
  name  = var.container_name
  image = docker_image.app.image_id

  ports {
    internal = var.app_port
    external = var.app_port
  }

  restart = "unless-stopped"
}

output "app_url" {
  value       = "http://localhost:${var.app_port}/?n=3"
  description = "Local URL to check the running web application"
}