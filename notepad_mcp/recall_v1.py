import re
import unicodedata

def norm(value):
    return unicodedata.normalize('NFKC', str(value or '')).casefold()

def recall(rows, query, limit=5):
    q = norm(query).strip()[:128]
    terms = set()
    for word in re.findall(r'[一-鿿]+|[a-z0-9]+', q):
        if '一' <= word[0] <= '鿿':
            terms.update(word[i:i+2] for i in range(len(word)-1))
        elif len(word)>1:
            terms.add(word)
    if not terms:
        return []
    hits = []
    for row in rows:
        fields = [(norm(row.get(k)),w) for k,w in [('title',5),('tags',3),('content',1)]]
        matched = {t for t in terms if any(t in s for s,w in fields)}
        if not matched or (len(terms)>3 and len(matched)<2):
            continue
        score = sum(w*(8*(q in s)+sum(t in s for t in matched)) for s,w in fields)
        body = str(row.get('content') or '')
        start = max(0,min((fields[2][0].find(t) for t in matched if t in fields[2][0]),default=0)-36)
        hits.append(dict(id=row['id'], title=str(row.get('title') or '')[:80], updated_at=row.get('updated_at'), excerpt=body[start:start+120], score=score))
    return sorted(hits,key=lambda h:(h['score'],str(h['updated_at'])),reverse=True)[:max(1,min(10,limit))]
