# StreamColumnUpdate

One column of an [`UpdateStreamRequest`].

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**indexed** | **bool** | &#x60;true&#x60; adds a text index to a &#x60;large_text&#x60; column. Rows stored from then on are indexed at once, and the rows stored before are indexed in the background: the column shows &#x60;backfilling&#x60; until they are. &#x60;false&#x60; is accepted only on a column without a text index, and changes nothing. | 
**name** | **str** | Column name. | 

## Example

```python
from hotdata.models.stream_column_update import StreamColumnUpdate

# TODO update the JSON string below
json = "{}"
# create an instance of StreamColumnUpdate from a JSON string
stream_column_update_instance = StreamColumnUpdate.from_json(json)
# print the JSON string representation of the object
print(StreamColumnUpdate.to_json())

# convert the object into a dict
stream_column_update_dict = stream_column_update_instance.to_dict()
# create an instance of StreamColumnUpdate from a dict
stream_column_update_from_dict = StreamColumnUpdate.from_dict(stream_column_update_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


