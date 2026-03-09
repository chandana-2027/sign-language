import h5py

with h5py.File('asl_classifier.h5','r') as f:
    print("Keys in file:", list(f.keys()))
    print("\nModel weights groups:")
    if 'model_weights' in f:
        for group_name in f['model_weights'].keys():
            print(f"  {group_name}")
    print("\nModel config:")
    config = f.attrs.get('model_config')
    if config:
        if isinstance(config, bytes):
            config = config.decode('utf-8')
        print(config[:500])
