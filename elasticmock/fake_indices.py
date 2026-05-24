# -*- coding: utf-8 -*-

from elasticsearch.client.indices import IndicesClient
from elasticsearch.client.utils import query_params


class FakeIndicesClient(IndicesClient):

    @query_params('master_timeout', 'timeout')
    def create(self, index, body=None, params=None, headers=None):
        documents_dict = self.__get_documents_dict()
        if index not in documents_dict:
            documents_dict[index] = []
            return {'acknowledged': True}
        return {'acknowledged': False, 'error': 'index_already_exists_exception'}

    @query_params('allow_no_indices', 'expand_wildcards', 'ignore_unavailable',
                  'local')
    def exists(self, index, params=None, headers=None):
        return index in self.__get_documents_dict()

    @query_params('allow_no_indices', 'expand_wildcards', 'force',
                  'ignore_unavailable', 'operation_threading')
    def refresh(self, index=None, params=None, headers=None):
        if index is None:
            for idx in self.__get_documents_dict().keys():
                pass
        return {'_shards': {'successful': 1, 'failed': 0, 'total': 1}}

    @query_params('master_timeout', 'timeout')
    def delete(self, index, params=None, headers=None):
        documents_dict = self.__get_documents_dict()
        if index in documents_dict:
            del documents_dict[index]
            return {'acknowledged': True}
        return {'acknowledged': False, 'error': 'index_not_found_exception'}

    @query_params('allow_no_indices', 'expand_wildcards', 'ignore_unavailable',
                  'master_timeout', 'timeout')
    def get(self, index, params=None, headers=None):
        documents_dict = self.__get_documents_dict()
        if index in documents_dict:
            return {
                index: {
                    'aliases': {},
                    'mappings': {},
                    'settings': {
                        'index': {
                            'creation_date': '123456789',
                            'number_of_shards': '1',
                            'number_of_replicas': '1',
                            'uuid': 'fake_uuid',
                            'version': {'created': '1234567'},
                            'provided_name': index
                        }
                    }
                }
            }
        return {}

    @query_params('allow_no_indices', 'expand_wildcards', 'flat_settings',
                  'ignore_unavailable', 'include_defaults', 'local',
                  'master_timeout')
    def get_mapping(self, index=None, doc_type=None, params=None, headers=None):
        documents_dict = self.__get_documents_dict()
        indices = self._normalize_index_to_list(index, documents_dict)
        
        result = {}
        for idx in indices:
            result[idx] = {
                'mappings': {
                    '_doc': {
                        'properties': {}
                    }
                }
            }
        return result

    @query_params('allow_no_indices', 'expand_wildcards', 'ignore_unavailable',
                  'master_timeout', 'timeout')
    def put_mapping(self, body, index=None, doc_type=None, params=None, headers=None):
        return {'acknowledged': True}

    @query_params('allow_no_indices', 'expand_wildcards', 'ignore_unavailable',
                  'local')
    def get_alias(self, index=None, name=None, params=None, headers=None):
        documents_dict = self.__get_documents_dict()
        indices = self._normalize_index_to_list(index, documents_dict)
        
        result = {}
        for idx in indices:
            result[idx] = {
                'aliases': {}
            }
        return result

    @query_params('master_timeout', 'timeout')
    def put_alias(self, index, name, body=None, params=None, headers=None):
        return {'acknowledged': True}

    @query_params('master_timeout', 'timeout')
    def delete_alias(self, index, name, params=None, headers=None):
        return {'acknowledged': True}

    @query_params('allow_no_indices', 'expand_wildcards', 'ignore_unavailable',
                  'local')
    def exists_alias(self, name, index=None, params=None, headers=None):
        return False

    @query_params('allow_no_indices', 'expand_wildcards', 'ignore_unavailable',
                  'local', 'master_timeout')
    def get_field_mapping(self, fields, index=None, doc_type=None, params=None, headers=None):
        documents_dict = self.__get_documents_dict()
        indices = self._normalize_index_to_list(index, documents_dict)
        
        result = {}
        for idx in indices:
            result[idx] = {
                'mappings': {
                    '_doc': {
                        'field_mappings': {}
                    }
                }
            }
        return result

    @query_params('master_timeout', 'timeout')
    def open(self, index, params=None, headers=None):
        return {'acknowledged': True}

    @query_params('master_timeout', 'timeout')
    def close(self, index, params=None, headers=None):
        return {'acknowledged': True}

    @query_params('allow_no_indices', 'expand_wildcards', 'ignore_unavailable',
                  'master_timeout', 'timeout')
    def clear_cache(self, index=None, params=None, headers=None):
        return {'_shards': {'successful': 1, 'failed': 0, 'total': 1}}

    @query_params('allow_no_indices', 'expand_wildcards', 'ignore_unavailable',
                  'master_timeout', 'timeout')
    def flush(self, index=None, params=None, headers=None):
        return {'_shards': {'successful': 1, 'failed': 0, 'total': 1}}

    @query_params('allow_no_indices', 'expand_wildcards', 'ignore_unavailable',
                  'master_timeout', 'timeout')
    def forcemerge(self, index=None, params=None, headers=None):
        return {'_shards': {'successful': 1, 'failed': 0, 'total': 1}}

    @query_params('allow_no_indices', 'expand_wildcards', 'ignore_unavailable',
                  'master_timeout', 'timeout')
    def stats(self, index=None, params=None, headers=None):
        return {
            '_shards': {'successful': 1, 'failed': 0, 'total': 1},
            '_all': {'total': {'docs': {'count': 0, 'deleted': 0}}}
        }

    def __get_documents_dict(self):
        return self.client._FakeElasticsearch__documents_dict

    def _normalize_index_to_list(self, index, documents_dict):
        if index is None:
            return list(documents_dict.keys())
        elif isinstance(index, str):
            return [index]
        elif isinstance(index, list):
            return index
        else:
            raise ValueError("Invalid param 'index'")