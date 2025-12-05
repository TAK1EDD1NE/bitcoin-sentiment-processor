from azure.eventhub import EventHubConsumerClient
from config import EH_CONNECTION_STRING, EH_NAME
import threading
import queue

def read_events():
    event_queue = queue.Queue()
    
    print("🔍 Connecting to Event Hub...")
    print(f"Event Hub Name: {EH_NAME}")

    def on_event(partition_context, event):
        print(f"✅ Event received from partition {partition_context.partition_id}")
        event_queue.put(event.body_as_str())

    def on_error(partition_context, error):
        print(f"❌ Error: {error}")

    def on_partition_initialize(partition_context):
        print(f"📥 Partition {partition_context.partition_id} initialized")

    def on_partition_close(partition_context, reason):
        print(f"📤 Partition {partition_context.partition_id} closed: {reason}")

    client = EventHubConsumerClient.from_connection_string(
        EH_CONNECTION_STRING,
        consumer_group="$Default",
        eventhub_name=EH_NAME,
    )

    def run_client():
        try:
            print("🚀 Starting Event Hub listener...")
            with client:
                client.receive(
                    on_event=on_event,
                    # on_error=on_error,
                    # on_partition_initialize=on_partition_initialize,
                    # on_partition_close=on_partition_close,
                    starting_position="-1"  # Start from the beginning
                )
        except Exception as e:
            print(f"💥 EventHub client error: {e}")
            import traceback
            traceback.print_exc()

    thread = threading.Thread(target=run_client, daemon=True)
    thread.start()

    print("⏳ Waiting for events...")
    
    while True:
        try:
            tweet = event_queue.get(timeout=5)
            # print(f"📨 Processing event: {tweet[:100]}...")
            yield {"text": tweet}
        except queue.Empty:
            print("⏰ No events received in last 5 seconds...")
            continue