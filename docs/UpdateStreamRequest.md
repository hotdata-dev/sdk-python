# UpdateStreamRequest

Request body for PATCH /streams/{stream_id}

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**columns** | [**List[StreamColumnUpdate]**](StreamColumnUpdate.md) | The columns to change. Each names a column of the stream. | 

## Example

```python
from hotdata.models.update_stream_request import UpdateStreamRequest

# TODO update the JSON string below
json = "{}"
# create an instance of UpdateStreamRequest from a JSON string
update_stream_request_instance = UpdateStreamRequest.from_json(json)
# print the JSON string representation of the object
print(UpdateStreamRequest.to_json())

# convert the object into a dict
update_stream_request_dict = update_stream_request_instance.to_dict()
# create an instance of UpdateStreamRequest from a dict
update_stream_request_from_dict = UpdateStreamRequest.from_dict(update_stream_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


