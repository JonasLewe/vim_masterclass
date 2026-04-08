terraform {
  required_version = ">= 1.5.0"

  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }

  backend "s3" {
    bucket = "pipeline-terraform-state"
    key    = "prod/terraform.tfstate"
    region = "us-east-1"
  }
}

provider "aws" {
  region = var.aws_region
}

variable "aws_region" {
  description = "AWS region for all resources"
  type        = string
  default     = "us-east-1"
}

variable "environment" {
  description = "Deployment environment"
  type        = string
  default     = "production"
}

# --- S3 Bucket for pipeline data ---
resource "aws_s3_bucket" "data" {
  bucket = "pipeline-data-${var.environment}"

  tags = {
    Name        = "Pipeline Data"
    Environment = var.environment
  }
}

resource "aws_s3_bucket_versioning" "data" {
  bucket = aws_s3_bucket.data.id

  versioning_configuration {
    status = "Enabled"
  }
}

# --- EC2 Instance ---
resource "aws_instance" "worker" {
  ami           = "ami-0c55b159cbfafe1f0"
  instance_type = "t3.medium"
  key_name      = "pipeline-key"

  vpc_security_group_ids = [aws_security_group.worker.id]

  root_block_device {
    volume_size = 50
    volume_type = "gp3"
  }

  tags = {
    Name        = "pipeline-worker"
    Environment = var.environment
  }
}

resource "aws_security_group" "worker" {
  name        = "pipeline-worker-sg"
  description = "Security group for pipeline worker instances"

  ingress {
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = ["10.0.0.0/8"]
  }

  egress {
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }

  tags = {
    Name = "pipeline-worker-sg"
  }
}

# --- RDS PostgreSQL ---
resource "aws_db_instance" "postgres" {
  identifier     = "pipeline-db-${var.environment}"
  engine         = "postgres"
  engine_version = "16.2"
  instance_class = "db.t3.medium"

  allocated_storage     = 50
  max_allocated_storage = 200
  storage_type          = "gp3"

  db_name  = "pipeline"
  username = "pipeline_admin"
  password = var.db_password

  multi_az               = true
  publicly_accessible    = false
  skip_final_snapshot    = false
  deletion_protection    = true
  backup_retention_period = 7

  tags = {
    Name        = "pipeline-database"
    Environment = var.environment
  }
}

variable "db_password" {
  description = "Master password for the RDS instance"
  type        = string
  sensitive   = true
}

output "s3_bucket_arn" {
  value = aws_s3_bucket.data.arn
}

output "rds_endpoint" {
  value = aws_db_instance.postgres.endpoint
}

output "worker_public_ip" {
  value = aws_instance.worker.public_ip
}
