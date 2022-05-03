<template>
  <div class="card">
    <div class="card-header border-0 pt-6">
      <!--begin::Card title-->
      <div class="card-title">
        <!--begin::Search-->
        <div class="d-flex align-items-center position-relative my-1">
          <span class="svg-icon svg-icon-1 position-absolute ms-6">
            <inline-svg src="media/icons/duotune/general/gen021.svg" />
          </span>
          <input
            type="text"
            v-model="search"
            @input="searchItems()"
            class="form-control form-control-solid w-250px ps-15"
            placeholder="Search Product Link"
          />
        </div>
        <!--end::Search-->
      </div>
      <!--begin::Card title-->
      <!--begin::Card toolbar-->
      <div class="card-toolbar">
        <!--begin::Toolbar-->
        <div
          v-if="checkedProductLinks.length === 0"
          class="d-flex justify-content-end"
          data-kt-customer-table-toolbar="base"
        >
          <!--begin::Export-->
          <button
            type="button"
            class="btn btn-light-primary me-3"
            data-bs-toggle="modal"
            data-bs-target="#kt_customers_export_modal"
          >
            <span class="svg-icon svg-icon-2">
              <inline-svg src="media/icons/duotune/arrows/arr078.svg" />
            </span>
            Export
          </button>
          <!--end::Export-->
          <!--begin::Add customer-->
          <button
            type="button"
            class="btn btn-primary"
            data-bs-toggle="modal"
            data-bs-target="#kt_modal_add_customer"
          >
            <span class="svg-icon svg-icon-2">
              <inline-svg src="media/icons/duotune/arrows/arr075.svg" />
            </span>
            Add Product Link
          </button>
          <!--end::Add customer-->
        </div>
        <!--end::Toolbar-->
        <!--begin::Group actions-->
        <div
          v-else
          class="d-flex justify-content-end align-items-center"
          data-kt-customer-table-toolbar="selected"
        >
          <div class="fw-bolder me-5">
            <span class="me-2">{{ checkedCustomers.length }}</span
            >Selected
          </div>
          <button
            type="button"
            class="btn btn-danger"
            @click="deleteFewProductLinks()"
          >
            Delete Selected
          </button>
        </div>
        <!--end::Group actions-->
        <!--begin::Group actions-->
        <div
          class="d-flex justify-content-end align-items-center d-none"
          data-kt-customer-table-toolbar="selected"
        >
          <div class="fw-bolder me-5">
            <span
              class="me-2"
              data-kt-customer-table-select="selected_count"
            ></span
            >Selected
          </div>
          <button
            type="button"
            class="btn btn-danger"
            data-kt-customer-table-select="delete_selected"
          >
            Delete Selected
          </button>
        </div>
        <!--end::Group actions-->
      </div>
      <!--end::Card toolbar-->
    </div>
    <div class="card-body pt-0">
      <Suspense>
        <template #fallback>
          <span>Loading</span>
        </template>
        <template #default>
          <Datatable
            :table-data="tableData"
            :table-header="tableHeader"
            :enable-items-per-page-dropdown="true"
          >
            <template v-slot:cell-checkbox="{ row: product_link }">
              <div
                class="form-check form-check-sm form-check-custom form-check-solid"
              >
                <input
                  class="form-check-input"
                  type="checkbox"
                  :value="product_link.id"
                  v-model="checkedProductLinks"
                />
              </div>
            </template>
            <template v-slot:cell-store_link_domain="{ row: product_link }">
              {{ product_link.store_link_domain }}
            </template>
            <template v-slot:cell-product_name="{ row: product_link }">
              {{ product_link.product_name }}
            </template>
            <template v-slot:cell-store_link="{ row: product_link }">
              <a
                :href="product_link.store_link"
                class="text-gray-600 text-hover-primary mb-1"
                target="_blank"
              >
                {{ product_link.store_link }}
              </a>
            </template>
            <template v-slot:cell-size="{ row: product_link }">
              {{ product_link.size }}
            </template>
            <template v-slot:cell-color="{ row: product_link }">
              {{ product_link.color }}
            </template>
            <template v-slot:cell-sku="{ row: product_link }">
              {{ product_link.sku }}
            </template>
            <template v-slot:cell-is_active="{ row: product_link }">
              <div
                class="form-check form-check-sm form-check-custom form-check-solid"
              >
                <input
                  class="form-check-input"
                  type="checkbox"
                  :value="product_link.is_active"
                  :checked="product_link.is_active"
                />
              </div>
            </template>
            <template v-slot:cell-updated_at="{ row: product_link }">
              {{ product_link.updated_at }}
            </template>
            <template v-slot:cell-actions="{ row: product_link }">
              <a
                href="#"
                class="btn btn-sm btn-light btn-active-light-primary"
                data-kt-menu-trigger="click"
                data-kt-menu-placement="bottom-end"
                data-kt-menu-flip="top-end"
                >Actions
                <span class="svg-icon svg-icon-5 m-0">
                  <inline-svg src="media/icons/duotune/arrows/arr072.svg" />
                </span>
              </a>
              <!--begin::Menu-->
              <div
                class="menu menu-sub menu-sub-dropdown menu-column menu-rounded menu-gray-600 menu-state-bg-light-primary fw-bold fs-7 w-125px py-4"
                data-kt-menu="true"
              >
                <!--begin::Menu item-->
                <div class="menu-item px-3">
                  <router-link
                    to="/apps/customers/customer-details"
                    class="menu-link px-3"
                    >View</router-link
                  >
                </div>
                <!--end::Menu item-->
                <!--begin::Menu item-->
                <div class="menu-item px-3">
                  <a
                    @click="deleteProductLink(product_link.id)"
                    class="menu-link px-3"
                    >Delete</a
                  >
                </div>
                <!--end::Menu item-->
              </div>
              <!--end::Menu-->
            </template>
          </Datatable>
        </template>
      </Suspense>
    </div>
  </div>
  <ExportCustomerModal></ExportCustomerModal>
  <AddCustomerModal></AddCustomerModal>
</template>

<script lang="ts">
import { defineComponent, onMounted, ref } from "vue";
import { getModule } from "vuex-module-decorators";
import { Actions, Mutations } from "@/store/enums/StoreEnums";
import Datatable from "@/components/kt-datatable/KTDatatable.vue";
import ExportCustomerModal from "@/components/modals/forms/ExportCustomerModal.vue";
import AddCustomerModal from "@/components/modals/forms/AddProductLinkModal.vue";
import { setCurrentPageBreadcrumbs } from "@/core/helpers/breadcrumb";
import { IProductLink } from "@/core/data/product-links";
import ProductLinkModule from "@/store/modules/ProductLinkModule";

export default defineComponent({
  name: "product-link-listing",
  components: {
    Datatable,
    ExportCustomerModal,
    AddCustomerModal,
  },
  setup() {
    const checkedProductLinks = ref([]);
    const tableHeader = ref([
      {
        key: "checkbox",
        sortable: false,
      },
      {
        name: "Domain",
        key: "store_link_domain",
        sortable: true,
      },
      {
        name: "Link",
        key: "store_link",
        sortable: true,
      },
      {
        name: "Product Name",
        key: "product_name",
        sortable: true,
      },
      {
        name: "Size",
        key: "size",
        sortable: true,
      },
      {
        name: "Color",
        key: "color",
        sortable: true,
      },
      {
        name: "SKU",
        key: "sku",
        sortable: true,
      },
      {
        name: "Active",
        key: "is_active",
        sortable: true,
      },
      {
        name: "Last Updated",
        key: "updated_at",
        sortable: true,
      },
      {
        name: "Actions",
        key: "actions",
      },
    ]);
    const productLinkModule = getModule(ProductLinkModule);
    productLinkModule[Actions.LIST_PRODUCT_LINK]();
    const tableData = ref<Array<IProductLink>>(
      productLinkModule.getProductLinkList
    );
    const initProductLink = ref<Array<IProductLink>>([]);

    onMounted(() => {
      setCurrentPageBreadcrumbs("Product Links", ["Apps"]);
      initProductLink.value.splice(
        0,
        tableData.value.length,
        ...tableData.value
      );
    });

    const deleteFewProductLinks = () => {
      checkedProductLinks.value.forEach((item) => {
        deleteProductLink(item);
      });
      checkedProductLinks.value.length = 0;
    };

    const deleteProductLink = (id) => {
      for (let i = 0; i < tableData.value.length; i++) {
        if (tableData.value[i].id === id) {
          tableData.value.splice(i, 1);
        }
      }
    };

    const search = ref<string>("");
    const searchItems = () => {
      tableData.value.splice(
        0,
        tableData.value.length,
        ...initProductLink.value
      );
      if (search.value !== "") {
        let results: Array<IProductLink> = [];
        for (let j = 0; j < tableData.value.length; j++) {
          if (searchingFunc(tableData.value[j], search.value)) {
            results.push(tableData.value[j]);
          }
        }
        tableData.value.splice(0, tableData.value.length, ...results);
      }
    };

    const searchingFunc = (obj, value): boolean => {
      for (let key in obj) {
        if (!Number.isInteger(obj[key]) && !(typeof obj[key] === "object")) {
          if (obj[key].indexOf(value) != -1) {
            return true;
          }
        }
      }
      return false;
    };

    return {
      tableData,
      tableHeader,
      deleteProductLink,
      search,
      searchItems,
      checkedProductLinks,
      deleteFewProductLinks,
    };
  },
});
</script>
