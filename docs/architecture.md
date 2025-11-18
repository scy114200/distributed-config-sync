# Architecture Design – distributed-config-sync

## 1. Overview
`distributed-config-sync` is a lightweight distributed configuration system designed to provide:
- Centralized configuration management  
- Version tracking  
- Real-time update propagation  
- Client-side caching  

This document describes the system architecture, modules, and interactions.

---

## 2. High-Level Architecture

```
               +----------------------+
               |   Admin Dashboard    |
               +----------+-----------+
                          |
                          v
                 (REST API Gateway)
                          |
+-------------------------+---------------------------+
|                         |                           |
v                         v                           v
Config Storage       Version Manager            Event Dispatcher
(JSON/SQLite)        (History, Rollback)        (WebSocket/PubSub)
|                         |                           |
|                         | emits version change      |
|                         +-------------+-------------+
|                                       |
+---------------------------------------+
                                        |
                                        v
                               +------------------+
                               |   Client Apps    |
                               |(SDK / HTTP / WS) |
                               +------------------+
```

---

## 3. Module Responsibilities

### **Config Storage**
- Persists configuration values  
- Can use JSON, YAML, SQLite  
- Exposes read/write APIs internally  

### **Version Manager**
- Increments version number on each change  
- Maintains change history  
- Provides rollback capability  

### **Event Dispatcher**
- Notifies clients of updates  
- Uses WebSocket / long-polling  

### **Client SDK**
- Fetches config  
- Subscribes to update events  
- Maintains local caching  

---

## 4. Data Flow

### **Config update**
1. Admin updates config through API  
2. Version Manager saves new version  
3. Config Storage writes data  
4. Event Dispatcher pushes notifications  
5. Clients update local cache  

### **Client fetch**
1. Client sends GET /config  
2. API Gateway reads latest stored version  
3. Response delivered with metadata  

---

## 5. Planned Extensions
- Role-based access control  
- Dashboard UI  
- Clustered config storage  
- Delta-based config diff transmission  

---

## 6. Technology Stack
- Python / FastAPI  
- WebSocket  
- SQLite / JSON  
- Docker (optional)  
