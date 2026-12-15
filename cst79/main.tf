resource "aws_s3_bucket" "data" {
  bucket = "cst79-public-bucket"
  acl    = "public-read"
}

resource "aws_security_group" "open" {
  name = "cst79-open"
  ingress {
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }
}
