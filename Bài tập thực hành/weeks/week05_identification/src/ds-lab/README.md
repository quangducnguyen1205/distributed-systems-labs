# ds-lab (Identification: ARP + DNS)

This lab simulates **4 Ubuntu 18.04 machines** on the same internal Docker bridge network `dsnet` with subnet `192.168.1.0/24`.

Static IP plan:

- `ns1`  → `192.168.1.20`
- `ns2`  → `192.168.1.21`
- `host1` → `192.168.1.100`
- `host2` → `192.168.1.101`

## Start the lab (macOS)

From this folder:

```bash
docker compose up -d
```

Check containers:

```bash
docker compose ps
```

## Verify IP addresses

Check each container’s IP using `ip a` (or `ip route`).

```bash
docker exec -it ns1  ip a
docker exec -it ns2  ip a
docker exec -it host1 ip a
docker exec -it host2 ip a
```

Alternative (routes):

```bash
docker exec -it host1 ip route
```

## Ping tests

```bash
docker exec -it host1 ping -c 3 host2
docker exec -it host1 ping -c 3 ns1
```

## Enter a container

```bash
docker exec -it <name> bash
```

Example:

```bash
docker exec -it host1 bash
```

## Suggested packages to install (inside a container)

After entering a container:

```bash
apt-get update
apt-get install -y iputils-ping net-tools tcpdump
```

## Troubleshooting

- If using an old Docker Compose version: use `docker-compose` instead of `docker compose`.
- If the container has no IP / ping doesn’t work: install `iproute2`, `iputils-ping`:

```bash
apt-get update
apt-get install -y iproute2 iputils-ping
```

- If you want to clean up the lab:

```bash
docker compose down -v
```
