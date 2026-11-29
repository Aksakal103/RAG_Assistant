from vector_store import VectorStore


def test_exact_sources_without_embedding():
    class Collection:
        def get(self, **kwargs):
            assert kwargs['where'] == {'source': {'$in': ['a.md']}}
            return {'ids':['a.md_rev_10','a.md_rev_2'], 'documents':['ten','two'], 'metadatas':[{'source':'a.md'}]*2}
    store = VectorStore.__new__(VectorStore)
    store.collection = Collection()
    assert [r['text'] for r in store.exact_sources(['a.md'])] == ['two','ten']
