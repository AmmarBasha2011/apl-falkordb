"""مولّد تلقائياً — مكتبة falkordb لـ APL.

مكتبة falkordb للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية falkordb، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FALKORDB_FUNCS = {
    "فالكوردب_اسينسيو_جراف_اسينك_جراف": "falkordb.asyncio.graph.AsyncGraph",
    "فالكوردب_اسينسيو_جراف_اسينك_جراف_أسقط_نود_فريد_كونسترينت": "falkordb.asyncio.graph.AsyncGraph.drop_node_unique_constraint",
    "فالكوردب_اسينسيو_جراف_اسينك_جراف_أسقط_نود_فولتيكست_فهرس": "falkordb.asyncio.graph.AsyncGraph.drop_node_fulltext_index",
    "فالكوردب_اسينسيو_جراف_اسينك_جراف_أسقط_نود_فيكتور_فهرس": "falkordb.asyncio.graph.AsyncGraph.drop_node_vector_index",
    "فالكوردب_اسينسيو_جراف_اسينك_جراف_أسقط_نود_مانداتوري_كونسترينت": "falkordb.asyncio.graph.AsyncGraph.drop_node_mandatory_constraint",
    "فالكوردب_اسينسيو_جراف_اسينك_جراف_أسقط_نود_مدى_فهرس": "falkordb.asyncio.graph.AsyncGraph.drop_node_range_index",
    "فالكوردب_اسينسيو_جراف_اسينك_جراف_أسقط_يدج_فريد_كونسترينت": "falkordb.asyncio.graph.AsyncGraph.drop_edge_unique_constraint",
    "فالكوردب_اسينسيو_جراف_اسينك_جراف_أسقط_يدج_فولتيكست_فهرس": "falkordb.asyncio.graph.AsyncGraph.drop_edge_fulltext_index",
    "فالكوردب_اسينسيو_جراف_اسينك_جراف_أسقط_يدج_فيكتور_فهرس": "falkordb.asyncio.graph.AsyncGraph.drop_edge_vector_index",
    "فالكوردب_اسينسيو_جراف_اسينك_جراف_أسقط_يدج_مانداتوري_كونسترينت": "falkordb.asyncio.graph.AsyncGraph.drop_edge_mandatory_constraint",
    "فالكوردب_اسينسيو_جراف_اسينك_جراف_أسقط_يدج_مدى_فهرس": "falkordb.asyncio.graph.AsyncGraph.drop_edge_range_index",
    "فالكوردب_اسينسيو_جراف_اسينك_جراف_إنشاء_نود_فريد_كونسترينت": "falkordb.asyncio.graph.AsyncGraph.create_node_unique_constraint",
    "فالكوردب_اسينسيو_جراف_اسينك_جراف_إنشاء_نود_فولتيكست_فهرس": "falkordb.asyncio.graph.AsyncGraph.create_node_fulltext_index",
    "فالكوردب_اسينسيو_جراف_اسينك_جراف_إنشاء_نود_فيكتور_فهرس": "falkordb.asyncio.graph.AsyncGraph.create_node_vector_index",
    "فالكوردب_اسينسيو_جراف_اسينك_جراف_إنشاء_نود_مانداتوري_كونسترينت": "falkordb.asyncio.graph.AsyncGraph.create_node_mandatory_constraint",
    "فالكوردب_اسينسيو_جراف_اسينك_جراف_إنشاء_نود_مدى_فهرس": "falkordb.asyncio.graph.AsyncGraph.create_node_range_index",
    "فالكوردب_اسينسيو_جراف_اسينك_جراف_إنشاء_يدج_فريد_كونسترينت": "falkordb.asyncio.graph.AsyncGraph.create_edge_unique_constraint",
    "فالكوردب_اسينسيو_جراف_اسينك_جراف_إنشاء_يدج_فولتيكست_فهرس": "falkordb.asyncio.graph.AsyncGraph.create_edge_fulltext_index",
    "فالكوردب_اسينسيو_جراف_اسينك_جراف_إنشاء_يدج_فيكتور_فهرس": "falkordb.asyncio.graph.AsyncGraph.create_edge_vector_index",
    "فالكوردب_اسينسيو_جراف_اسينك_جراف_إنشاء_يدج_مانداتوري_كونسترينت": "falkordb.asyncio.graph.AsyncGraph.create_edge_mandatory_constraint",
    "فالكوردب_اسينسيو_جراف_اسينك_جراف_إنشاء_يدج_مدى_فهرس": "falkordb.asyncio.graph.AsyncGraph.create_edge_range_index",
    "فالكوردب_اسينسيو_جراف_اسينك_جراف_احذف": "falkordb.asyncio.graph.AsyncGraph.delete",
    "فالكوردب_اسينسيو_جراف_اسينك_جراف_استدعاء_بروسيدور": "falkordb.asyncio.graph.AsyncGraph.call_procedure",
    "فالكوردب_اسينسيو_جراف_اسينك_جراف_انسخ": "falkordb.asyncio.graph.AsyncGraph.copy",
    "فالكوردب_اسينسيو_جراف_اسينك_جراف_بروفيل": "falkordb.asyncio.graph.AsyncGraph.profile",
    "فالكوردب_اسينسيو_جراف_اسينك_جراف_رو_كويري": "falkordb.asyncio.graph.AsyncGraph.ro_query",
    "فالكوردب_اسينسيو_جراف_اسينك_جراف_سلولوج": "falkordb.asyncio.graph.AsyncGraph.slowlog",
    "فالكوردب_اسينسيو_جراف_اسينك_جراف_سلولوج_ريسيت": "falkordb.asyncio.graph.AsyncGraph.slowlog_reset",
    "فالكوردب_اسينسيو_جراف_اسينك_جراف_قائمة_كونسترينتس": "falkordb.asyncio.graph.AsyncGraph.list_constraints",
    "فالكوردب_اسينسيو_جراف_اسينك_جراف_قائمة_ينديسيس": "falkordb.asyncio.graph.AsyncGraph.list_indices",
    "فالكوردب_اسينسيو_جراف_اسينك_جراف_كويري": "falkordb.asyncio.graph.AsyncGraph.query",
    "فالكوردب_اسينسيو_جراف_اسينك_جراف_يكسبلين": "falkordb.asyncio.graph.AsyncGraph.explain",
    "فالكوردب_اسينسيو_جراف_ستشيما_جراف_ستشيما": "falkordb.asyncio.graph_schema.GraphSchema",
    "فالكوردب_اسينسيو_جراف_ستشيما_جراف_ستشيما_امسح": "falkordb.asyncio.graph_schema.GraphSchema.clear",
    "فالكوردب_اسينسيو_جراف_ستشيما_جراف_ستشيما_جلب_بروبيرتي": "falkordb.asyncio.graph_schema.GraphSchema.get_property",
    "فالكوردب_اسينسيو_جراف_ستشيما_جراف_ستشيما_جلب_ريلاتيون": "falkordb.asyncio.graph_schema.GraphSchema.get_relation",
    "فالكوردب_اسينسيو_جراف_ستشيما_جراف_ستشيما_جلب_لابيل": "falkordb.asyncio.graph_schema.GraphSchema.get_label",
    "فالكوردب_اسينسيو_جراف_ستشيما_جراف_ستشيما_ريفريش": "falkordb.asyncio.graph_schema.GraphSchema.refresh",
    "فالكوردب_اسينسيو_جراف_ستشيما_جراف_ستشيما_ريفريش_بروبيرتيس": "falkordb.asyncio.graph_schema.GraphSchema.refresh_properties",
    "فالكوردب_اسينسيو_جراف_ستشيما_جراف_ستشيما_ريفريش_ريلاتيونس": "falkordb.asyncio.graph_schema.GraphSchema.refresh_relations",
    "فالكوردب_اسينسيو_جراف_ستشيما_جراف_ستشيما_ريفريش_لابيلس": "falkordb.asyncio.graph_schema.GraphSchema.refresh_labels",
    "فالكوردب_اسينسيو_فالكوردب_فالكور_DB": "falkordb.asyncio.falkordb.FalkorDB",
    "فالكوردب_اسينسيو_فالكوردب_فالكور_DB_إعداد_جلب": "falkordb.asyncio.falkordb.FalkorDB.config_get",
    "فالكوردب_اسينسيو_فالكوردب_فالكور_DB_إعداد_ضبط": "falkordb.asyncio.falkordb.FalkorDB.config_set",
    "فالكوردب_اسينسيو_فالكوردب_فالكور_DB_اكلوس": "falkordb.asyncio.falkordb.FalkorDB.aclose",
    "فالكوردب_اسينسيو_فالكوردب_فالكور_DB_سيليكت_جراف": "falkordb.asyncio.falkordb.FalkorDB.select_graph",
    "فالكوردب_اسينسيو_فالكوردب_فالكور_DB_فروم_ورل": "falkordb.asyncio.falkordb.FalkorDB.from_url",
    "فالكوردب_اسينسيو_فالكوردب_فالكور_DB_قائمة_جرافس": "falkordb.asyncio.falkordb.FalkorDB.list_graphs",
    "فالكوردب_اسينسيو_فالكوردب_فالكور_DB_ودف_احذف": "falkordb.asyncio.falkordb.FalkorDB.udf_delete",
    "فالكوردب_اسينسيو_فالكوردب_فالكور_DB_ودف_حمّل": "falkordb.asyncio.falkordb.FalkorDB.udf_load",
    "فالكوردب_اسينسيو_فالكوردب_فالكور_DB_ودف_فلوش": "falkordb.asyncio.falkordb.FalkorDB.udf_flush",
    "فالكوردب_اسينسيو_فالكوردب_فالكور_DB_ودف_قائمة": "falkordb.asyncio.falkordb.FalkorDB.udf_list",
    "فالكوردب_اسينسيو_كلوستير_كلوستير_كون": "falkordb.asyncio.cluster.Cluster_Conn",
    "فالكوردب_اسينسيو_كلوستير_هل_كلوستير": "falkordb.asyncio.cluster.Is_Cluster",
    "فالكوردب_اسينسيو_كويري_نتيجة_بارس_سكالار": "falkordb.asyncio.query_result.parse_scalar",
    "فالكوردب_اسينسيو_كويري_نتيجة_كويري_نتيجة": "falkordb.asyncio.query_result.QueryResult",
    "فالكوردب_اسينسيو_كويري_نتيجة_كويري_نتيجة_بارس": "falkordb.asyncio.query_result.QueryResult.parse",
    "فالكوردب_اسينسيو_كويري_نتيجة_نتيجة_ضبط_سكالار_أنواع": "falkordb.asyncio.query_result.ResultSetScalarTypes",
    "فالكوردب_جراف_جراف": "falkordb.graph.Graph",
    "فالكوردب_جراف_جراف_أسقط_نود_فريد_كونسترينت": "falkordb.graph.Graph.drop_node_unique_constraint",
    "فالكوردب_جراف_جراف_أسقط_نود_فولتيكست_فهرس": "falkordb.graph.Graph.drop_node_fulltext_index",
    "فالكوردب_جراف_جراف_أسقط_نود_فيكتور_فهرس": "falkordb.graph.Graph.drop_node_vector_index",
    "فالكوردب_جراف_جراف_أسقط_نود_مانداتوري_كونسترينت": "falkordb.graph.Graph.drop_node_mandatory_constraint",
    "فالكوردب_جراف_جراف_أسقط_نود_مدى_فهرس": "falkordb.graph.Graph.drop_node_range_index",
    "فالكوردب_جراف_جراف_أسقط_يدج_فريد_كونسترينت": "falkordb.graph.Graph.drop_edge_unique_constraint",
    "فالكوردب_جراف_جراف_أسقط_يدج_فولتيكست_فهرس": "falkordb.graph.Graph.drop_edge_fulltext_index",
    "فالكوردب_جراف_جراف_أسقط_يدج_فيكتور_فهرس": "falkordb.graph.Graph.drop_edge_vector_index",
    "فالكوردب_جراف_جراف_أسقط_يدج_مانداتوري_كونسترينت": "falkordb.graph.Graph.drop_edge_mandatory_constraint",
    "فالكوردب_جراف_جراف_أسقط_يدج_مدى_فهرس": "falkordb.graph.Graph.drop_edge_range_index",
    "فالكوردب_جراف_جراف_إنشاء_نود_فريد_كونسترينت": "falkordb.graph.Graph.create_node_unique_constraint",
    "فالكوردب_جراف_جراف_إنشاء_نود_فولتيكست_فهرس": "falkordb.graph.Graph.create_node_fulltext_index",
    "فالكوردب_جراف_جراف_إنشاء_نود_فيكتور_فهرس": "falkordb.graph.Graph.create_node_vector_index",
    "فالكوردب_جراف_جراف_إنشاء_نود_مانداتوري_كونسترينت": "falkordb.graph.Graph.create_node_mandatory_constraint",
    "فالكوردب_جراف_جراف_إنشاء_نود_مدى_فهرس": "falkordb.graph.Graph.create_node_range_index",
    "فالكوردب_جراف_جراف_إنشاء_يدج_فريد_كونسترينت": "falkordb.graph.Graph.create_edge_unique_constraint",
    "فالكوردب_جراف_جراف_إنشاء_يدج_فولتيكست_فهرس": "falkordb.graph.Graph.create_edge_fulltext_index",
    "فالكوردب_جراف_جراف_إنشاء_يدج_فيكتور_فهرس": "falkordb.graph.Graph.create_edge_vector_index",
    "فالكوردب_جراف_جراف_إنشاء_يدج_مانداتوري_كونسترينت": "falkordb.graph.Graph.create_edge_mandatory_constraint",
    "فالكوردب_جراف_جراف_إنشاء_يدج_مدى_فهرس": "falkordb.graph.Graph.create_edge_range_index",
    "فالكوردب_جراف_جراف_احذف": "falkordb.graph.Graph.delete",
    "فالكوردب_جراف_جراف_استدعاء_بروسيدور": "falkordb.graph.Graph.call_procedure",
    "فالكوردب_جراف_جراف_انسخ": "falkordb.graph.Graph.copy",
    "فالكوردب_جراف_جراف_بروفيل": "falkordb.graph.Graph.profile",
    "فالكوردب_جراف_جراف_رو_كويري": "falkordb.graph.Graph.ro_query",
    "فالكوردب_جراف_جراف_سلولوج": "falkordb.graph.Graph.slowlog",
    "فالكوردب_جراف_جراف_سلولوج_ريسيت": "falkordb.graph.Graph.slowlog_reset",
    "فالكوردب_جراف_جراف_قائمة_كونسترينتس": "falkordb.graph.Graph.list_constraints",
    "فالكوردب_جراف_جراف_قائمة_ينديسيس": "falkordb.graph.Graph.list_indices",
    "فالكوردب_جراف_جراف_كويري": "falkordb.graph.Graph.query",
    "فالكوردب_جراف_جراف_يكسبلين": "falkordb.graph.Graph.explain",
    "فالكوردب_جراف_ستشيما_جراف_ستشيما": "falkordb.graph_schema.GraphSchema",
    "فالكوردب_جراف_ستشيما_جراف_ستشيما_امسح": "falkordb.graph_schema.GraphSchema.clear",
    "فالكوردب_جراف_ستشيما_جراف_ستشيما_جلب_بروبيرتي": "falkordb.graph_schema.GraphSchema.get_property",
    "فالكوردب_جراف_ستشيما_جراف_ستشيما_جلب_ريلاتيون": "falkordb.graph_schema.GraphSchema.get_relation",
    "فالكوردب_جراف_ستشيما_جراف_ستشيما_جلب_لابيل": "falkordb.graph_schema.GraphSchema.get_label",
    "فالكوردب_جراف_ستشيما_جراف_ستشيما_ريفريش": "falkordb.graph_schema.GraphSchema.refresh",
    "فالكوردب_جراف_ستشيما_جراف_ستشيما_ريفريش_بروبيرتيس": "falkordb.graph_schema.GraphSchema.refresh_properties",
    "فالكوردب_جراف_ستشيما_جراف_ستشيما_ريفريش_ريلاتيونس": "falkordb.graph_schema.GraphSchema.refresh_relations",
    "فالكوردب_جراف_ستشيما_جراف_ستشيما_ريفريش_لابيلس": "falkordb.graph_schema.GraphSchema.refresh_labels",
    "فالكوردب_سينتينيل_سينتينيل_كون": "falkordb.sentinel.Sentinel_Conn",
    "فالكوردب_سينتينيل_سينتينيل_ماستير": "falkordb.sentinel.Sentinel_Master",
    "فالكوردب_سينتينيل_فالكور_DB_سينتينيل_ريديس": "falkordb.sentinel.FalkorDBSentinelRedis",
    "فالكوردب_سينتينيل_فالكور_DB_سينتينيل_ماناجيد_SSL_كونيكتيون": "falkordb.sentinel.FalkorDBSentinelManagedSSLConnection",
    "فالكوردب_سينتينيل_فالكور_DB_سينتينيل_ماناجيد_كونيكتيون": "falkordb.sentinel.FalkorDBSentinelManagedConnection",
    "فالكوردب_سينتينيل_فالكور_DB_سينتينيل_ماناجيد_كونيكتيون_اقرأ_ريسبونس": "falkordb.sentinel.FalkorDBSentinelManagedConnection.read_response",
    "فالكوردب_سينتينيل_فالكور_DB_سينتينيل_ماناجيد_كونيكتيون_كونيكت_إلى": "falkordb.sentinel.FalkorDBSentinelManagedConnection.connect_to",
    "فالكوردب_سينتينيل_فالكور_DB_سينتينيل_ماناجيد_كونيكتيون_كونيكت_تشيك_هيلث": "falkordb.sentinel.FalkorDBSentinelManagedConnection.connect_check_health",
    "فالكوردب_سينتينيل_هل_اكتب": "falkordb.sentinel.Is_Write",
    "فالكوردب_سينتينيل_هل_سينتينيل": "falkordb.sentinel.Is_Sentinel",
    "فالكوردب_فالكوردب_فالكور_DB": "falkordb.falkordb.FalkorDB",
    "فالكوردب_فالكوردب_فالكور_DB_أغلق": "falkordb.falkordb.FalkorDB.close",
    "فالكوردب_فالكوردب_فالكور_DB_إعداد_جلب": "falkordb.falkordb.FalkorDB.config_get",
    "فالكوردب_فالكوردب_فالكور_DB_إعداد_ضبط": "falkordb.falkordb.FalkorDB.config_set",
    "فالكوردب_فالكوردب_فالكور_DB_سيليكت_جراف": "falkordb.falkordb.FalkorDB.select_graph",
    "فالكوردب_فالكوردب_فالكور_DB_فروم_ورل": "falkordb.falkordb.FalkorDB.from_url",
    "فالكوردب_فالكوردب_فالكور_DB_قائمة_جرافس": "falkordb.falkordb.FalkorDB.list_graphs",
    "فالكوردب_فالكوردب_فالكور_DB_ودف_احذف": "falkordb.falkordb.FalkorDB.udf_delete",
    "فالكوردب_فالكوردب_فالكور_DB_ودف_حمّل": "falkordb.falkordb.FalkorDB.udf_load",
    "فالكوردب_فالكوردب_فالكور_DB_ودف_فلوش": "falkordb.falkordb.FalkorDB.udf_flush",
    "فالكوردب_فالكوردب_فالكور_DB_ودف_قائمة": "falkordb.falkordb.FalkorDB.udf_list",
    "فالكوردب_كلوستير_كلوستير_كون": "falkordb.cluster.Cluster_Conn",
    "فالكوردب_كلوستير_هل_كلوستير": "falkordb.cluster.Is_Cluster",
    "فالكوردب_كويري_نتيجة_بارس_سكالار": "falkordb.query_result.parse_scalar",
    "فالكوردب_كويري_نتيجة_كويري_نتيجة": "falkordb.query_result.QueryResult",
    "فالكوردب_كويري_نتيجة_نتيجة_ضبط_سكالار_أنواع": "falkordb.query_result.ResultSetScalarTypes",
    "فالكوردب_مسار_مسار": "falkordb.path.Path",
    "فالكوردب_مسار_مسار_آخر_نود": "falkordb.path.Path.last_node",
    "فالكوردب_مسار_مسار_أول_نود": "falkordb.path.Path.first_node",
    "فالكوردب_مسار_مسار_جلب_نود": "falkordb.path.Path.get_node",
    "فالكوردب_مسار_مسار_جلب_يدج": "falkordb.path.Path.get_edge",
    "فالكوردب_مسار_مسار_نود_عدد": "falkordb.path.Path.node_count",
    "فالكوردب_مسار_مسار_نوديس": "falkordb.path.Path.nodes",
    "فالكوردب_مسار_مسار_يدج_عدد": "falkordb.path.Path.edge_count",
    "فالكوردب_مسار_مسار_يدجيس": "falkordb.path.Path.edges",
    "فالكوردب_نود_نود": "falkordb.node.Node",
    "فالكوردب_نود_نود_إلى_نص": "falkordb.node.Node.to_string",
    "فالكوردب_هيلبيرس_سترينجيفي_بارام_قيمة": "falkordb.helpers.stringify_param_value",
    "فالكوردب_هيلبيرس_كوت_نص": "falkordb.helpers.quote_string",
    "فالكوردب_هيلبيرس_هل_سيرفير_نمط": "falkordb.helpers.is_server_mode",
    "فالكوردب_يدج_يدج": "falkordb.edge.Edge",
    "فالكوردب_يدج_يدج_إلى_نص": "falkordb.edge.Edge.to_string",
    "فالكوردب_يكسيبتيونس_ستشيما_فيرسيون_ميسماتش_استثناء": "falkordb.exceptions.SchemaVersionMismatchException",
    "فالكوردب_يكسيكوتيون_بلان_بروفيل_إحصاءات": "falkordb.execution_plan.ProfileStats",
    "فالكوردب_يكسيكوتيون_بلان_وبيراتيون": "falkordb.execution_plan.Operation",
    "فالكوردب_يكسيكوتيون_بلان_وبيراتيون_ألحق_تشيلد": "falkordb.execution_plan.Operation.append_child",
    "فالكوردب_يكسيكوتيون_بلان_وبيراتيون_تشيلد_عدد": "falkordb.execution_plan.Operation.child_count",
    "فالكوردب_يكسيكوتيون_بلان_يكسيكوتيون_بلان": "falkordb.execution_plan.ExecutionPlan",
    "فالكوردب_يكسيكوتيون_بلان_يكسيكوتيون_بلان_كوليكت_وبيراتيونس": "falkordb.execution_plan.ExecutionPlan.collect_operations",
}

FALKORDB_CONSTS = {
    "فالكوردب_اسينسيو_جراف_COPY_CMD": "falkordb.asyncio.graph.COPY_CMD",
    "فالكوردب_اسينسيو_جراف_GRAPH_LIST_كونسترينتس": "falkordb.asyncio.graph.GRAPH_LIST_CONSTRAINTS",
    "فالكوردب_اسينسيو_جراف_GRAPH_ينديكسيس": "falkordb.asyncio.graph.GRAPH_INDEXES",
    "فالكوردب_اسينسيو_جراف_QUERY_CMD": "falkordb.asyncio.graph.QUERY_CMD",
    "فالكوردب_اسينسيو_جراف_RO_QUERY_CMD": "falkordb.asyncio.graph.RO_QUERY_CMD",
    "فالكوردب_اسينسيو_جراف_احذف_CMD": "falkordb.asyncio.graph.DELETE_CMD",
    "فالكوردب_اسينسيو_جراف_بروفيل_CMD": "falkordb.asyncio.graph.PROFILE_CMD",
    "فالكوردب_اسينسيو_جراف_ستشيما_DB_بروبيرتيكيس": "falkordb.asyncio.graph_schema.DB_PROPERTYKEYS",
    "فالكوردب_اسينسيو_جراف_ستشيما_DB_ريلاتيونشيبتيبيس": "falkordb.asyncio.graph_schema.DB_RELATIONSHIPTYPES",
    "فالكوردب_اسينسيو_جراف_ستشيما_DB_لابيلس": "falkordb.asyncio.graph_schema.DB_LABELS",
    "فالكوردب_اسينسيو_جراف_سلولوج_CMD": "falkordb.asyncio.graph.SLOWLOG_CMD",
    "فالكوردب_اسينسيو_جراف_يكسبلين_CMD": "falkordb.asyncio.graph.EXPLAIN_CMD",
    "فالكوردب_اسينسيو_فالكوردب_LIST_CMD": "falkordb.asyncio.falkordb.LIST_CMD",
    "فالكوردب_اسينسيو_فالكوردب_UDF_CMD": "falkordb.asyncio.falkordb.UDF_CMD",
    "فالكوردب_اسينسيو_فالكوردب_إعداد_CMD": "falkordb.asyncio.falkordb.CONFIG_CMD",
    "فالكوردب_اسينسيو_كويري_نتيجة_NODES_ديليتيد": "falkordb.asyncio.query_result.NODES_DELETED",
    "فالكوردب_اسينسيو_كويري_نتيجة_NODES_كريتيد": "falkordb.asyncio.query_result.NODES_CREATED",
    "فالكوردب_اسينسيو_كويري_نتيجة_بروبيرتيس_SET": "falkordb.asyncio.query_result.PROPERTIES_SET",
    "فالكوردب_اسينسيو_كويري_نتيجة_بروبيرتيس_ريموفيد": "falkordb.asyncio.query_result.PROPERTIES_REMOVED",
    "فالكوردب_اسينسيو_كويري_نتيجة_ريلاتيونشيبس_ديليتيد": "falkordb.asyncio.query_result.RELATIONSHIPS_DELETED",
    "فالكوردب_اسينسيو_كويري_نتيجة_ريلاتيونشيبس_كريتيد": "falkordb.asyncio.query_result.RELATIONSHIPS_CREATED",
    "فالكوردب_اسينسيو_كويري_نتيجة_لابيلس_ADDED": "falkordb.asyncio.query_result.LABELS_ADDED",
    "فالكوردب_اسينسيو_كويري_نتيجة_لابيلس_ريموفيد": "falkordb.asyncio.query_result.LABELS_REMOVED",
    "فالكوردب_اسينسيو_كويري_نتيجة_مخزّن_يكسيكوتيون": "falkordb.asyncio.query_result.CACHED_EXECUTION",
    "فالكوردب_اسينسيو_كويري_نتيجة_ينتيرنال_يكسيكوتيون_TIME": "falkordb.asyncio.query_result.INTERNAL_EXECUTION_TIME",
    "فالكوردب_اسينسيو_كويري_نتيجة_ينديسيس_ديليتيد": "falkordb.asyncio.query_result.INDICES_DELETED",
    "فالكوردب_اسينسيو_كويري_نتيجة_ينديسيس_كريتيد": "falkordb.asyncio.query_result.INDICES_CREATED",
    "فالكوردب_جراف_COPY_CMD": "falkordb.graph.COPY_CMD",
    "فالكوردب_جراف_GRAPH_LIST_كونسترينتس": "falkordb.graph.GRAPH_LIST_CONSTRAINTS",
    "فالكوردب_جراف_GRAPH_ينديكسيس": "falkordb.graph.GRAPH_INDEXES",
    "فالكوردب_جراف_QUERY_CMD": "falkordb.graph.QUERY_CMD",
    "فالكوردب_جراف_RO_QUERY_CMD": "falkordb.graph.RO_QUERY_CMD",
    "فالكوردب_جراف_احذف_CMD": "falkordb.graph.DELETE_CMD",
    "فالكوردب_جراف_بروفيل_CMD": "falkordb.graph.PROFILE_CMD",
    "فالكوردب_جراف_ستشيما_DB_بروبيرتيكيس": "falkordb.graph_schema.DB_PROPERTYKEYS",
    "فالكوردب_جراف_ستشيما_DB_ريلاتيونشيبتيبيس": "falkordb.graph_schema.DB_RELATIONSHIPTYPES",
    "فالكوردب_جراف_ستشيما_DB_لابيلس": "falkordb.graph_schema.DB_LABELS",
    "فالكوردب_جراف_سلولوج_CMD": "falkordb.graph.SLOWLOG_CMD",
    "فالكوردب_جراف_يكسبلين_CMD": "falkordb.graph.EXPLAIN_CMD",
    "فالكوردب_سينتينيل_NOT_يكسيكوتيد": "falkordb.sentinel.NOT_EXECUTED",
    "فالكوردب_فالكوردب_LIST_CMD": "falkordb.falkordb.LIST_CMD",
    "فالكوردب_فالكوردب_UDF_CMD": "falkordb.falkordb.UDF_CMD",
    "فالكوردب_فالكوردب_إعداد_CMD": "falkordb.falkordb.CONFIG_CMD",
    "فالكوردب_كويري_نتيجة_NODES_ديليتيد": "falkordb.query_result.NODES_DELETED",
    "فالكوردب_كويري_نتيجة_NODES_كريتيد": "falkordb.query_result.NODES_CREATED",
    "فالكوردب_كويري_نتيجة_بروبيرتيس_SET": "falkordb.query_result.PROPERTIES_SET",
    "فالكوردب_كويري_نتيجة_بروبيرتيس_ريموفيد": "falkordb.query_result.PROPERTIES_REMOVED",
    "فالكوردب_كويري_نتيجة_ريلاتيونشيبس_ديليتيد": "falkordb.query_result.RELATIONSHIPS_DELETED",
    "فالكوردب_كويري_نتيجة_ريلاتيونشيبس_كريتيد": "falkordb.query_result.RELATIONSHIPS_CREATED",
    "فالكوردب_كويري_نتيجة_لابيلس_ADDED": "falkordb.query_result.LABELS_ADDED",
    "فالكوردب_كويري_نتيجة_لابيلس_ريموفيد": "falkordb.query_result.LABELS_REMOVED",
    "فالكوردب_كويري_نتيجة_مخزّن_يكسيكوتيون": "falkordb.query_result.CACHED_EXECUTION",
    "فالكوردب_كويري_نتيجة_ينتيرنال_يكسيكوتيون_TIME": "falkordb.query_result.INTERNAL_EXECUTION_TIME",
    "فالكوردب_كويري_نتيجة_ينديسيس_ديليتيد": "falkordb.query_result.INDICES_DELETED",
    "فالكوردب_كويري_نتيجة_ينديسيس_كريتيد": "falkordb.query_result.INDICES_CREATED",
}

IMPORT_MODULES = ['falkordb', 'falkordb.asyncio.cluster', 'falkordb.asyncio.falkordb', 'falkordb.asyncio.graph', 'falkordb.asyncio.graph_schema', 'falkordb.asyncio.query_result', 'falkordb.cluster', 'falkordb.edge', 'falkordb.exceptions', 'falkordb.execution_plan', 'falkordb.falkordb', 'falkordb.graph', 'falkordb.graph_schema', 'falkordb.helpers', 'falkordb.node', 'falkordb.path', 'falkordb.query_result', 'falkordb.sentinel']
IMPORT_CHECK = r"(?<![\w.])(?:falkordb)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FALKORDB_HELP = [
    "# falkordb - مكتبة falkordb للغة APL",
]

_FALKORDB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _falkordb_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FALKORDB_CONSTS:
        return FALKORDB_CONSTS[word]
    if word in FALKORDB_FUNCS:
        return FALKORDB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FALKORDB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FALKORDB_TOKEN.sub(_falkordb_replace, text)
