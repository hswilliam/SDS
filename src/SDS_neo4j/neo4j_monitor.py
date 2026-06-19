import neo4j

NEO4J_BOLT_URI = "bolt://8.162.5.232:7687"
NEO4J_BOLT_AUTH = ("neo4j", "Rikka2021")

def get_file_tag_graph():
    """获取 File -> Tag 图结构, 返回前端可直接使用的 nodes / edges"""

    driver = None # 预先定义

    try:
        driver = neo4j.GraphDatabase.driver(NEO4J_BOLT_URI, auth=NEO4J_BOLT_AUTH)
        with driver.session() as session:
            cypher = """
            MATCH (f:File)-[r:TAGGED_WITH]->(t:Tag)
            RETURN f, r, t
            """

            nodes = {}
            edges = []

            result = session.run(cypher)

            for record in result:
                f = record["f"]
                t = record["t"]
                r = record["r"]

                # File 节点
                file_cid = f.get("cid")
                file_name = f.get("filename", file_cid)
                file_id = f"file_{file_cid}"
                if file_id not in nodes:
                    nodes[file_id] = {
                        "id": file_id,
                        "label": "File",
                        "name": file_name
                    }

                # Tag 节点
                tag_name = t.get("name")
                tag_id = f"tag_{tag_name}"
                if tag_id not in nodes:
                    nodes[tag_id] = {
                        "id": tag_id,
                        "label": "Tag",
                        "name": tag_name
                    }

                # 关系
                edges.append({
                    "from": file_id,
                    "to": tag_id,
                    "type": r.type
                })

            return {
                "nodes": list(nodes.values()),
                "edges": edges
            }

    except Exception as e:
        return f"Neo4j ERROR: {str(e)}"

    finally:
        if driver is not None:
            driver.close()

# 测试代码
if __name__ == "__main__":
    graph = get_file_tag_graph()

    import json
    print(json.dumps(graph, indent=2, ensure_ascii=False))