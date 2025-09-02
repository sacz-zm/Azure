import tkinter as tk
from tkinter import ttk, messagebox
import os
from typing import Dict


class AzureVMCreator:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Azure VM Erstellen")
        self.root.geometry("480x600")
        self.root.configure(bg="#007FFF")
        self.root.grid_columnconfigure(1, weight=1)

        self.setup_styles()

        self.location_display = ["North Europe", "Mexico Central", "East US"]
        self.location_map: Dict[str, str] = {
            "North Europe": "northeurope",
            "Mexico Central": "mexicocentral",
            "East US": "eastus"
        }

        self.resource_group_var = tk.StringVar(value="tn_sascha_czoske")
        self.vm_name_var = tk.StringVar()
        self.location_var = tk.StringVar()
        self.vm_size_var = tk.StringVar()
        self.vnet_prefix_var = tk.StringVar()
        self.nsg_var = tk.BooleanVar(value=False)
        self.rdp_var = tk.BooleanVar(value=False)
        self.public_ip_var = tk.BooleanVar(value=False)
        self.username_var = tk.StringVar()
        self.password_var = tk.StringVar()

        self.create_widgets()

    def setup_styles(self) -> None:
        style = ttk.Style()
        style.theme_use('default')
        style.configure("TLabel", background="#007FFF", foreground="white")
        style.configure("TButton", font=("Arial", 12, "bold"), padding=10)
        style.configure(
            "Header.TLabel",
            background="#007FFF",
            foreground="white",
            font=("Arial", 13, "bold")
        )

    def create_widgets(self) -> None:
        self.create_section_header("Virtuelle Maschine", 0)
        self.create_resource_group_field(1)
        self.create_vm_name_field(2)
        self.create_location_field(3)
        self.create_vm_size_field(4)

        self.create_section_header("Netzwerk", 5)
        self.create_vnet_field(6)
        self.create_nsg_field(7)
        self.create_rdp_field(8)
        self.create_public_ip_field(9)

        self.create_section_header("Benutzer", 10)
        self.create_username_field(11)
        self.create_password_field(12)

        self.create_submit_button(13)

    def create_section_header(self, text: str, row: int) -> None:
        ttk.Label(
            self.root,
            text=text,
            style="Header.TLabel"
        ).grid(row=row, column=0, columnspan=2, sticky="w", padx=10, pady=(15, 5))

    def create_resource_group_field(self, row: int) -> None:
        ttk.Label(self.root, text="Resource Group:").grid(
            row=row, column=0, sticky="w", padx=10, pady=5
        )
        ttk.Entry(self.root, width=30, textvariable=self.resource_group_var).grid(
            row=row, column=1, padx=10, pady=5, sticky="ew"
        )

    def create_vm_name_field(self, row: int) -> None:
        ttk.Label(self.root, text="VM Name:").grid(
            row=row, column=0, sticky="w", padx=10, pady=10
        )
        ttk.Entry(self.root, width=30, textvariable=self.vm_name_var).grid(
            row=row, column=1, padx=10, pady=10, sticky="ew"
        )

    def create_location_field(self, row: int) -> None:
        ttk.Label(self.root, text="Location:").grid(
            row=row, column=0, sticky="w", padx=10, pady=5
        )
        ttk.Combobox(
            self.root,
            textvariable=self.location_var,
            values=self.location_display,
            width=30
        ).grid(row=row, column=1, padx=10, pady=5, sticky="ew")

    def create_vm_size_field(self, row: int) -> None:
        ttk.Label(self.root, text="VM Größe:").grid(
            row=row, column=0, sticky="w", padx=10, pady=5
        )
        ttk.Combobox(
            self.root,
            textvariable=self.vm_size_var,
            values=["Standard_D2s_v3", "B1s", "B2ms"],
            width=30
        ).grid(row=row, column=1, padx=10, pady=5, sticky="ew")

    def create_vnet_field(self, row: int) -> None:
        ttk.Label(self.root, text="VNet Adressbereich:").grid(
            row=row, column=0, sticky="w", padx=10, pady=5
        )
        ttk.Combobox(
            self.root,
            textvariable=self.vnet_prefix_var,
            values=["10.0.0.0/16", "192.168.0.0/16", "172.16.0.0/16"],
            width=30
        ).grid(row=row, column=1, padx=10, pady=5, sticky="ew")

    def create_nsg_field(self, row: int) -> None:
        ttk.Label(self.root, text="Network Security Group (NSG)").grid(
            row=row, column=0, sticky="w", padx=10, pady=5
        )
        ttk.Checkbutton(
            self.root,
            text="Erstellen",
            variable=self.nsg_var,
            command=self.toggle_rdp_option
        ).grid(row=row, column=1, sticky="w", padx=10, pady=2)

    def create_rdp_field(self, row: int) -> None:
        ttk.Label(self.root, text="RDP-Port").grid(
            row=row, column=0, sticky="w", padx=10, pady=5
        )
        self.rdp_check = ttk.Checkbutton(
            self.root,
            text="Freigeben",
            variable=self.rdp_var
        )
        self.rdp_check.grid(row=row, column=1, sticky="w", padx=10, pady=2)
        self.rdp_check.config(state="disabled")

    def create_public_ip_field(self, row: int) -> None:
        ttk.Label(self.root, text="Public IP").grid(
            row=row, column=0, sticky="w", padx=10, pady=5
        )
        ttk.Checkbutton(
            self.root,
            text="Erstellen",
            variable=self.public_ip_var
        ).grid(row=row, column=1, sticky="w", padx=10, pady=2)

    def create_username_field(self, row: int) -> None:
        ttk.Label(self.root, text="Benutzername:").grid(
            row=row, column=0, sticky="w", padx=10, pady=5
        )
        ttk.Entry(self.root, width=30, textvariable=self.username_var).grid(
            row=row, column=1, padx=10, pady=5, sticky="ew"
        )

    def create_password_field(self, row: int) -> None:
        ttk.Label(self.root, text="Passwort:").grid(
            row=row, column=0, sticky="w", padx=10, pady=5
        )
        ttk.Entry(
            self.root, show="*", width=30, textvariable=self.password_var
        ).grid(row=row, column=1, padx=10, pady=5, sticky="ew")

    def create_submit_button(self, row: int) -> None:
        ttk.Button(
            self.root,
            text="VM erstellen",
            command=self.create_vm,
            style="TButton"
        ).grid(row=row, column=0, columnspan=2, pady=30, ipadx=40, ipady=4)

    def toggle_rdp_option(self) -> None:
        if self.nsg_var.get():
            self.rdp_check.config(state="normal")
        else:
            self.rdp_var.set(False)
            self.rdp_check.config(state="disabled")

    def get_subnet_prefix(self, vnet_prefix: str) -> str:
        if vnet_prefix.startswith("10."):
            return "10.0.1.0/24"
        elif vnet_prefix.startswith("192.168."):
            return "192.168.1.0/24"
        elif vnet_prefix.startswith("172.16."):
            return "172.16.1.0/24"
        return "192.168.1.0/24"

    def generate_powershell_script(
        self,
        resource_group: str,
        location: str,
        vm_name: str,
        vm_size: str,
        vnet_prefix: str,
        nsg: bool,
        rdp: bool,
        public_ip: bool,
        username: str,
        password: str
    ) -> str:
        subnet_prefix = self.get_subnet_prefix(vnet_prefix)
        nsg_ps = "$True" if nsg else "$False"
        rdp_ps = "$True" if rdp else "$False"
        public_ip_ps = "$True" if public_ip else "$False"

        ps_script = f'''
# Azure VM Deployment Script
# Generated by Azure VM Creator

# Set execution policy (if needed)
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser -Force

# Connect to Azure (if not already connected)
if (-not (Get-AzContext)) {{
    Connect-AzAccount
}}

# Set variables
$resourceGroup = "{resource_group}"
$location = "{location}"
$vmName = "{vm_name}"
$vmSize = "{vm_size}"
$vnetAddressPrefix = "{vnet_prefix}"

# Create resource group if it doesn't exist
if (-not (Get-AzResourceGroup -Name $resourceGroup -ErrorAction SilentlyContinue)) {{
    New-AzResourceGroup -Name $resourceGroup -Location $location
}}

# Create credential object
$securePassword = ConvertTo-SecureString "{password}" -AsPlainText -Force
$cred = New-Object System.Management.Automation.PSCredential ("{username}", $securePassword)

# Create virtual network and subnet
$subnetConfig = New-AzVirtualNetworkSubnetConfig -Name "default" -AddressPrefix {subnet_prefix}
$vnet = New-AzVirtualNetwork -ResourceGroupName $resourceGroup -Location $location `
    -Name "$vmName-vnet" -AddressPrefix $vnetAddressPrefix -Subnet $subnetConfig

# Create network security group if requested
$nsg = $null
if ({nsg_ps}) {{
    $nsgRules = @()
    if ({rdp_ps}) {{
        $nsgRuleRDP = New-AzNetworkSecurityRuleConfig -Name "RDP" `
            -Protocol Tcp -Direction Inbound -Priority 1000 `
            -SourceAddressPrefix * -SourcePortRange * `
            -DestinationAddressPrefix * -DestinationPortRange 3389 -Access Allow
        $nsgRules += $nsgRuleRDP
    }}
    $nsg = New-AzNetworkSecurityGroup -ResourceGroupName $resourceGroup -Location $location `
        -Name "$vmName-nsg" -SecurityRules $nsgRules
}}

# Create public IP if requested
$pip = $null
if ({public_ip_ps}) {{
    $pip = New-AzPublicIpAddress -ResourceGroupName $resourceGroup -Location $location `
        -Name "$vmName-pip" -AllocationMethod Static -Sku Standard -IdleTimeoutInMinutes 4
}}

# Create network interface
$nicParams = @{{
    Name = "$vmName-nic"
    ResourceGroupName = $resourceGroup
    Location = $location
    SubnetId = $vnet.Subnets[0].Id
}}

if ($nsg) {{ $nicParams.NetworkSecurityGroupId = $nsg.Id }}
if ($pip) {{ $nicParams.PublicIpAddressId = $pip.Id }}

$nic = New-AzNetworkInterface @nicParams

# Create VM configuration
$vmConfig = New-AzVMConfig -VMName $vmName -VMSize $vmSize
$vmConfig = Set-AzVMOperatingSystem -VM $vmConfig -Windows -ComputerName $vmName -Credential $cred
$vmConfig = Set-AzVMSourceImage -VM $vmConfig -PublisherName "MicrosoftWindowsServer" `
    -Offer "WindowsServer" -Skus "2025-datacenter-azure-edition" -Version "latest"
$vmConfig = Set-AzVMOSDisk -VM $vmConfig -Name "$vmName-osdisk" -CreateOption FromImage -StorageAccountType "StandardSSD_LRS"
$vmConfig = Add-AzVMNetworkInterface -VM $vmConfig -Id $nic.Id

# Create the virtual machine
New-AzVM -ResourceGroupName $resourceGroup -Location $location -VM $vmConfig -AsJob

Write-Host "VM deployment started as background job. Check status with: Get-Job"

if ($pip) {{
    Write-Host "Public IP address: $($pip.IpAddress)"
    Write-Host "Test RDP connection with: Test-NetConnection -ComputerName $($pip.IpAddress) -Port 3389"
}}
'''
        return ps_script

    def create_vm(self) -> None:
        resource_group = self.resource_group_var.get()
        location = self.location_map.get(self.location_var.get(), "")
        vm_name = self.vm_name_var.get()
        vm_size = self.vm_size_var.get()
        vnet_prefix = self.vnet_prefix_var.get()
        username = self.username_var.get()
        password = self.password_var.get()
        nsg = self.nsg_var.get()
        rdp = self.rdp_var.get()
        public_ip = self.public_ip_var.get()

        if not all([resource_group, location, vm_name, vm_size, vnet_prefix, username, password]):
            messagebox.showerror("Fehler", "Bitte füllen Sie alle erforderlichen Felder aus.")
            return

        ps_script = self.generate_powershell_script(
            resource_group, location, vm_name, vm_size, vnet_prefix,
            nsg, rdp, public_ip, username, password
        )

        desktop_path = os.path.join(os.path.expanduser("~"), "Desktop")
        file_path = os.path.join(desktop_path, f"azure_vm_{vm_name}.ps1")

        try:
            with open(file_path, "w", encoding="utf-8") as f:
                f.write(ps_script)
            messagebox.showinfo(
                "Erfolg",
                f"PowerShell-Skript wurde erstellt:\n{file_path}\n\n"
                "Führen Sie das Skript in PowerShell mit Administratorrechten aus."
            )
        except Exception as e:
            messagebox.showerror("Fehler", f"Fehler beim Erstellen der Datei:\n{str(e)}")


def main():
    root = tk.Tk()
    app = AzureVMCreator(root)
    root.mainloop()


if __name__ == "__main__":
    main()