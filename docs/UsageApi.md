# hotdata.UsageApi

All URIs are relative to *https://api.hotdata.dev*

Method | HTTP request | Description
------------- | ------------- | -------------
[**get_usage**](UsageApi.md#get_usage) | **GET** /v1/usage | Get workspace usage snapshot


# **get_usage**
> WorkspaceUsageResponse get_usage(since=since, until=until, include_storage=include_storage)

Get workspace usage snapshot

Get bytes scanned, query count and stream bytes ingested from `since` up to `until`, plus current storage size. Set `since` and `until` to the start and end of your billing period so the totals match your invoice.

### Example

* Api Key Authentication (WorkspaceId):
* Bearer Authentication (BearerAuth):

```python
import hotdata
from hotdata.models.workspace_usage_response import WorkspaceUsageResponse
from hotdata.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.hotdata.dev
# See configuration.py for a list of all supported configuration parameters.
configuration = hotdata.Configuration(
    host = "https://api.hotdata.dev"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: WorkspaceId
configuration.api_key['WorkspaceId'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['WorkspaceId'] = 'Bearer'

# Configure Bearer authorization: BearerAuth
configuration = hotdata.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with hotdata.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = hotdata.UsageApi(api_client)
    since = 'since_example' # str | Start of the period, as an ISO 8601 timestamp. Default: the start of the current calendar month, in UTC. (optional)
    until = 'until_example' # str | End of the period, as an ISO 8601 timestamp, exclusive. Default: no end. Stream bytes are counted by the minute, so `since` and `until` are each truncated to the start of their minute for them. (optional)
    include_storage = True # bool | Whether to measure the current storage footprint. Default: true. With false, the response has the period totals only, without `storage_bytes` and `storage_captured_at`, and the request skips the storage measurement, which on a large workspace lists many objects. (optional)

    try:
        # Get workspace usage snapshot
        api_response = api_instance.get_usage(since=since, until=until, include_storage=include_storage)
        print("The response of UsageApi->get_usage:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling UsageApi->get_usage: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **since** | **str**| Start of the period, as an ISO 8601 timestamp. Default: the start of the current calendar month, in UTC. | [optional] 
 **until** | **str**| End of the period, as an ISO 8601 timestamp, exclusive. Default: no end. Stream bytes are counted by the minute, so &#x60;since&#x60; and &#x60;until&#x60; are each truncated to the start of their minute for them. | [optional] 
 **include_storage** | **bool**| Whether to measure the current storage footprint. Default: true. With false, the response has the period totals only, without &#x60;storage_bytes&#x60; and &#x60;storage_captured_at&#x60;, and the request skips the storage measurement, which on a large workspace lists many objects. | [optional] 

### Return type

[**WorkspaceUsageResponse**](WorkspaceUsageResponse.md)

### Authorization

[WorkspaceId](../README.md#WorkspaceId), [BearerAuth](../README.md#BearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Workspace usage snapshot |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

