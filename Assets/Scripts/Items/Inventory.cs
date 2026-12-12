using System.Collections;
using UnityEngine;
using UnityEngine.UI;
using TheLastHope.Player;
using TheLastHope.UI;

namespace TheLastHope.Items
{
    public class Inventory : MonoBehaviour
    {
        public bool[] isFull;
        public GameObject[] slots;
        public bool inventoryOpen = false;
        private GameObject inventoryUI;
        private GameObject inGameUI;

        private Pause pause;
        private CharacterControl player;
        void Start()
        {
            pause = FindAnyObjectByType<Pause>();
            player = FindAnyObjectByType<CharacterControl>();
            inventoryUI = GameObject.Find("Inventory");
            inGameUI = GameObject.Find("In-Game");
            inventoryUI.SetActive(false);
            inventoryOpen = false;

        }

        void Update()
        {
            if (!pause.gamePaused && Input.GetKeyDown(KeyCode.I) && !inventoryOpen && !player.talking)
            {
                OpenInventory();
            }
            else
            {
                if (inventoryOpen && Input.GetKeyDown(KeyCode.I))
                {
                    CloseInventory();
                }
            }
        }

        private void RefreshSlots()
        {
            foreach (GameObject slot in slots)
            {
                Button button = slot.GetComponent<Button>();
                button.onClick.RemoveAllListeners();
                if (slot.transform.childCount > 0)
                {
                    button.interactable = true;
                    GameObject item = slot.transform.GetChild(0).gameObject;
                    button.onClick.AddListener(() => TriggerDes(item));
                }
                else
                {
                    button.interactable = false;
                }
            }
        }

        public void TriggerDes(GameObject inventoryItem)
        {
            inventoryItem.GetComponent<ItemDescription>().TriggerDescription();
        }
        public void OpenInventory()
        {
            inventoryUI.SetActive(true);
            inGameUI.SetActive(false);
            RefreshSlots();
            inventoryOpen = true;
            player.talking = true;
        }
        public void CloseInventory()
        {
            inventoryUI.SetActive(false);
            inGameUI.SetActive(true);
            inventoryOpen = false;
            player.talking = false;
        }
        public void RemoveItem(string name)
        {
            foreach (GameObject slot in slots)
            {
                if (slot.transform.childCount > 0 && slot.transform.GetChild(0).gameObject.name == name + " Inventory(Clone)")
                {
                    Destroy(slot.transform.GetChild(0).gameObject);
                }
            }
        }

    }
}
