<template>
  <!--begin::Dashboard-->
  <div class="row gy-5 g-xl-8">
    <div class="col-xxl-12">
      <div class="card">
        <!--begin::Card body-->
        <div class="card-body">
          <!--begin::Heading-->
          <div class="card-px text-center pt-20 pb-20">
            <!--begin::Title-->
            <h2 class="fs-2x fw-bolder mb-0 text-muted">
              Dashboard Coming Soon!
            </h2>
            <!--end::Title-->
          </div>
          <!--end::Heading-->
          <!--begin::Illustration-->
          <div class="text-center pb-15 px-5">
            <img
              src="/media/illustrations/sketchy-1/5.png"
              alt=""
              class="mw-100 h-200px h-sm-325px"
            />
          </div>
          <!--end::Illustration-->
        </div>
        <!--end::Card body-->
      </div>
    </div>
  </div>
  <!--end::Dashboard-->
</template>

<script lang="ts">
import { defineComponent, onMounted } from "vue";
import { setCurrentPageTitle } from "@/core/helpers/breadcrumb";

export default defineComponent({
  name: "main-dashboard",
  setup() {
    onMounted(() => {
      setCurrentPageTitle("Dashboard");
    });
  },
});
</script>
