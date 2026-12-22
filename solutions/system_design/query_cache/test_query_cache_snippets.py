import unittest

from solutions.system_design.query_cache.query_cache_snippets import QueryApi


class RecordingCache(object):
    """In-memory test double implementing Cache's get/set contract."""

    def __init__(self):
        self.entries = {}

    def get(self, query):
        return self.entries.get(query)

    def set(self, results, query):
        self.entries[query] = results


class ReverseIndex(object):

    def __init__(self, results):
        self.results = results
        self.queries = []

    def process_search(self, query):
        self.queries.append(query)
        return self.results


class NormalizingQueryApi(QueryApi):
    """Provide a parser because the solution leaves parsing to the reader."""

    def parse_query(self, query):
        return query.strip().lower()


class QueryApiTest(unittest.TestCase):

    def test_cache_miss_stores_results_under_normalized_query(self):
        cache = RecordingCache()
        results = ['title and snippet']
        reverse_index = ReverseIndex(results)
        api = NormalizingQueryApi(cache, reverse_index)

        self.assertEqual(api.process_query('  SYSTEM DESIGN  '), results)
        self.assertEqual(cache.entries, {'system design': results})
        self.assertEqual(reverse_index.queries, ['system design'])

    def test_repeated_query_uses_cached_results(self):
        cache = RecordingCache()
        results = 'a hashable result'
        reverse_index = ReverseIndex(results)
        api = NormalizingQueryApi(cache, reverse_index)

        self.assertEqual(api.process_query('System Design'), results)
        self.assertEqual(api.process_query('system design'), results)
        self.assertEqual(reverse_index.queries, ['system design'])

    def test_empty_result_list_is_a_cache_hit(self):
        cache = RecordingCache()
        cache.set([], 'no matches')
        reverse_index = ReverseIndex(['unexpected search'])
        api = NormalizingQueryApi(cache, reverse_index)

        self.assertEqual(api.process_query('No Matches'), [])
        self.assertEqual(reverse_index.queries, [])


if __name__ == '__main__':
    unittest.main()
