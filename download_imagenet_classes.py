import json
import urllib.request

def download_imagenet_classes():
    # URL for the complete ImageNet class mapping
    url = "https://raw.githubusercontent.com/anishathalye/imagenet-simple-labels/master/imagenet-simple-labels.json"
    
    try:
        # Download the labels
        with urllib.request.urlopen(url) as response:
            labels = json.loads(response.read().decode())
        
        # Save to file in the required format
        with open('imagenet_classes.json', 'w') as f:
            # Convert list to dict with string indices
            labels_dict = {str(i): label for i, label in enumerate(labels)}
            json.dump(labels_dict, f, indent=4)
            
        print("Successfully downloaded and saved ImageNet classes to imagenet_classes.json")
    except Exception as e:
        print(f"Error downloading ImageNet classes: {e}")

if __name__ == "__main__":
    download_imagenet_classes()
