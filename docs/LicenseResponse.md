# LicenseResponse

The license this instance runs under. Every field but `licensed` is present only when `licensed` is true.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**expires** | **date** | The last day the license is valid (UTC). It is valid through the end of this day. | [optional] 
**grace_days** | **int** | How many days after &#x60;expires&#x60; the instance keeps serving. | [optional] 
**install_id** | **str** | The ID of this installation, the same across restarts and for every instance that shares its catalog. | [optional] 
**issued** | **date** | The date the license was issued (UTC). | [optional] 
**kind** | [**LicenseKind**](LicenseKind.md) | Whether the license is paid or a trial. | [optional] 
**license_id** | **str** | The license&#39;s ID. | [optional] 
**licensed** | **bool** | Whether this instance runs under a license. Self-hosted installs do; instances that Hotdata hosts do not. | 
**org_id** | **str** | The ID of the organization the license was issued to. | [optional] 
**plan** | **str** | The plan the license is for. | [optional] 
**state** | [**LicenseState**](LicenseState.md) | Where the license stands today (UTC). &#x60;expiring&#x60; starts &#x60;warn_days&#x60; days before &#x60;expires&#x60; and includes the &#x60;expires&#x60; day itself. &#x60;grace&#x60; covers the &#x60;grace_days&#x60; days after it. Once those end the license is &#x60;expired&#x60; and the instance stops serving. | [optional] 
**warn_days** | **int** | How many days before &#x60;expires&#x60; the license starts to warn that it is expiring. | [optional] 

## Example

```python
from hotdata.models.license_response import LicenseResponse

# TODO update the JSON string below
json = "{}"
# create an instance of LicenseResponse from a JSON string
license_response_instance = LicenseResponse.from_json(json)
# print the JSON string representation of the object
print(LicenseResponse.to_json())

# convert the object into a dict
license_response_dict = license_response_instance.to_dict()
# create an instance of LicenseResponse from a dict
license_response_from_dict = LicenseResponse.from_dict(license_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


