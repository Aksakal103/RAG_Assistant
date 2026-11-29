from rag_pipeline import compact_exact_context

def test_exact_overlap():
    overlap = 'A complete repeated sentence with more than forty characters.'
    docs = [{'source':'a','text':'Start '+overlap},{'source':'a','text':overlap+' End'},{'source':'b','text':overlap+' End'}]
    result = compact_exact_context(docs)
    assert result[1]['text'] == 'End'
    assert result[2]['text'] == docs[2]['text']
    assert docs[1]['text'].startswith(overlap)
