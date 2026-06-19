resource "aws_ecs_cluster" "main" {
  name = "smartspace-cluster"
}

resource "aws_cloudwatch_log_group" "logs" {
  name              = "/ecs/smartspace"
  retention_in_days = 1
}

resource "aws_ecs_task_definition" "app" {

  family                   = "smartspace-task"
  requires_compatibilities = ["FARGATE"]

  network_mode = "awsvpc"

  cpu    = "256"
  memory = "512"

  execution_role_arn = aws_iam_role.ecs_execution_role.arn

  container_definitions = jsonencode([
    {
      name  = "smartspace"
      image = "${var.account_id}.dkr.ecr.${var.aws_region}.amazonaws.com/smartspace-ai:latest"

      essential = true

      portMappings = [
        {
          containerPort = 5000
          hostPort      = 5000
        }
      ]

      environment = [
        {
          name  = "GEMINI_API_KEY"
          value = var.gemini_api_key
        }
      ]

      logConfiguration = {
        logDriver = "awslogs"

        options = {
          awslogs-group         = "/ecs/smartspace"
          awslogs-region        = var.aws_region
          awslogs-stream-prefix = "ecs"
        }
      }
    }
  ])
}

resource "aws_ecs_service" "app" {

  name            = "smartspace-service"
  cluster         = aws_ecs_cluster.main.id
  task_definition = aws_ecs_task_definition.app.arn

  launch_type  = "FARGATE"
  desired_count = 1

  network_configuration {

    subnets = [
      aws_subnet.public.id
    ]

    security_groups = [
      aws_security_group.ecs_sg.id
    ]

    assign_public_ip = true
  }
}
